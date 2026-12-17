@echo off
rem Parçaları tek bir acil-kutuphane.zim dosyasında birleştirir (Windows).
copy /b acil-kutuphane.zim.parca00 + acil-kutuphane.zim.parca01 acil-kutuphane.zim.tmp >nul
set i=2
:dongu
set n=0%i%
set n=%n:~-2%
if exist acil-kutuphane.zim.parca%n% (
  copy /b acil-kutuphane.zim.tmp + acil-kutuphane.zim.parca%n% acil-kutuphane.zim.tmp2 >nul
  move /y acil-kutuphane.zim.tmp2 acil-kutuphane.zim.tmp >nul
  set /a i+=1
  goto dongu
)
move /y acil-kutuphane.zim.tmp acil-kutuphane.zim >nul
echo Tamam: acil-kutuphane.zim hazir.
pause
