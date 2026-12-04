#!/usr/bin/env python3
"""Launch the compiled NEXVO MODS terminal."""
import asyncio
import os
import sys
os.environ.setdefault('PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION', 'python')
try:
    print('\033[96m' + '╔══════════════════════════════╗' + '\033[0m')
    print('\033[96m' + '║         NEXVO MODS           ║' + '\033[0m')
    print('\033[96m' + '╚══════════════════════════════╝' + '\033[0m')
    from midx_guard import verify, ensure_requirements
    verify()
    import google_dns
    google_dns.install()
    ensure_requirements()
    google_dns.install()
    import midx_app
    asyncio.run(midx_app.main())
except KeyboardInterrupt:
    print('\n  Stopped.')
except Exception as exc:
    print('  Startup error: ' + str(exc), file=sys.stderr)
    raise SystemExit(1)
