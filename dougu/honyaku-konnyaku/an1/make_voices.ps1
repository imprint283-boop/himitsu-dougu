$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Speech

# System.Speech writes raw PCM to this stream. Signal the first audible sample.
Add-Type -TypeDefinition @'
using System;
using System.IO;

public sealed class AudiblePcmStream : MemoryStream
{
    private bool started;
    private const int Threshold = 164;

    public override void Write(byte[] buffer, int offset, int count)
    {
        if (!started)
        {
            for (int index = offset; index + 1 < offset + count; index += 2)
            {
                int sample = (short)(buffer[index] | (buffer[index + 1] << 8));
                if (Math.Abs(sample) >= Threshold)
                {
                    started = true;
                    Console.WriteLine("FIRST");
                    Console.Out.Flush();
                    break;
                }
            }
        }
        base.Write(buffer, offset, count);
    }

    public bool HasAudio { get { return started; } }
}
'@

$voice = [System.Speech.Synthesis.SpeechSynthesizer]::new()
$format = [System.Speech.AudioFormat.SpeechAudioFormatInfo]::new(
    16000, [System.Speech.AudioFormat.AudioBitsPerSample]::Sixteen,
    [System.Speech.AudioFormat.AudioChannel]::Mono
)
$names = @{ja='Microsoft Haruka Desktop'; en='Microsoft Zira Desktop'}
try {
    foreach ($name in $names.Values) {
        $voice.SelectVoice($name)
    }
    [Console]::WriteLine('READY')
    while ($null -ne ($line = [Console]::ReadLine())) {
        $turn = ConvertFrom-Json -InputObject $line
        $voice.SelectVoice($names[$turn.language])
        $pcm = [AudiblePcmStream]::new()
        try {
            $voice.SetOutputToAudioStream($pcm, $format)
            $voice.Speak($turn.text)
            $voice.SetOutputToNull()
            if (!$pcm.HasAudio) {
                throw 'No audible PCM was produced.'
            }
            [IO.File]::WriteAllBytes($turn.file, $pcm.ToArray())
            [Console]::WriteLine('DONE')
        } finally {
            $pcm.Dispose()
        }
    }
} finally {
    $voice.Dispose()
}
