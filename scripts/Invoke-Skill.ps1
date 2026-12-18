<#
.SYNOPSIS
PowerShell runner for standalone skill repository gro-webinar-workshop-conversion-funnel.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/gro-webinar-workshop-conversion-funnel'
)

$ErrorActionPreference = 'Stop'
$SkillId = '343'
$SkillSlug = 'gro-webinar-workshop-conversion-funnel'
$RepoUrl = 'https://github.com/vbc-official/gro-webinar-workshop-conversion-funnel.git'

$RequiredInputs = @(
    @{ Field = 'Topic, Speaker & Target Audience'; Detail = 'Specific pain point solved, speaker credibility, and ICP.' },
    @{ Field = 'Target Offer / Next Step'; Detail = 'Primary post-event CTA (Strategy Call, Free Trial, Cohort Seat, Discounted Bundle).' },
    @{ Field = 'Acquisition Channels'; Detail = 'Email list size, paid social budget, partner co-marketing, and registration page URL.' },
    @{ Field = 'Historical Show-Up & Replay Data'; Detail = 'Baseline live attendance rate, average watch duration, and replay-to-CTA conversion rate.' }
)
$Checklist = @(
    'Registration and thank-you page copy + calendar-invite spec.',
    'T-24h / T-1h / T-10m reminder sequence.',
    '45-minute slide-by-slide run-of-show outline.',
    'Segmented Attended vs. No-Show 5-day post-event follow-up sequence.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'High-Show-Up Webinar and Live Workshop Conversion Funnels'
            Category = 'Growth, Paid Ads & CRO'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
