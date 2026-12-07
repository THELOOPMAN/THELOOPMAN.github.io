$ErrorActionPreference = 'Stop'
Push-Location $PSScriptRoot
try {
    git push origin main
    if ($LASTEXITCODE -ne 0) { throw 'Failed to push source.' }
    $siteTree = git rev-parse 'HEAD:dist'
    if ($LASTEXITCODE -ne 0) { throw 'Commit dist changes before deployment.' }
    $parent = git ls-remote origin refs/heads/gh-pages
    if ($LASTEXITCODE -ne 0) { throw 'Failed to read deployment branch.' }
    if ($parent) {
        git fetch origin gh-pages
        if ($LASTEXITCODE -ne 0) { throw 'Failed to fetch deployment branch.' }
        $siteCommit = git commit-tree $siteTree -p origin/gh-pages -m 'Publish THELOOPMAN requirements'
    } else {
        $siteCommit = git commit-tree $siteTree -m 'Publish THELOOPMAN requirements'
    }
    if ($LASTEXITCODE -ne 0) { throw 'Failed to prepare deployment.' }
    git push origin "${siteCommit}:refs/heads/gh-pages"
    if ($LASTEXITCODE -ne 0) { throw 'Failed to publish site.' }
} finally { Pop-Location }
