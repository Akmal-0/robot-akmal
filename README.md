**ROBOT-AKMAL**  

Nama : Athaillah Akmal  
NIM : 4222401044  
Repositori tugas praktikum Version Control.  

**Struktur**  
- `hardware/` skematik, BOM, tautan CAD  
- `firmware/` low level control (program PID)  
- `ros2_ws/src/` paket ROS 2 (description, control, navigation, perception)  
- `docker/` lingkungan build  
- `docs/` dokumentasi  
- `.github/workflows/` pipeline CI
  
**Menjalankan unit test**  
```  
pip install pytest  
 pytest firmware  
   
```  
**Konvensi commit**  
Format `tipe(lingkup): deskripsi` (Conventional Commits): feat, fix, tune, refactor, test, docs, chore, ci.  
