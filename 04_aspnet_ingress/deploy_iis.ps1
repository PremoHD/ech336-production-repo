# Deploy ECH336 ASP.NET Core 8 ingress to IIS
# Requires AspNetCoreModuleV2
$siteName = "ECH336Ingress"
$appPool = "ECH336AppPool"
$physicalPath = "C:\inetpub\ech336"

Import-Module WebAdministration
New-WebAppPool -Name $appPool -Force
Set-ItemProperty IIS:\AppPools\$appPool -Name managedRuntimeVersion -Value ""
New-Website -Name $siteName -PhysicalPath $physicalPath -ApplicationPool $appPool -Port 8081 -Force
Write-Host "Deployed $siteName on port 8081"
