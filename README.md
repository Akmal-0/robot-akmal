# robot-akmal

Repositori tugas praktikum Version Control dan DevOps untuk Robotika (monorepo).

## Struktur
- `hardware/` skematik, BOM, tautan CAD
- `firmware/` low level control (program PID)
- `ros2_ws/src/` paket ROS 2 (description, control, navigation, perception)
- `docker/` lingkungan build
- `docs/` dokumentasi
- `.github/workflows/` pipeline CI

## Menjalankan unit test
```bash
pip install pytest
pytest firmware
```

## Konvensi commit
Format `tipe(lingkup): deskripsi` (Conventional Commits): feat, fix, tune, refactor, test, docs, chore, ci.
