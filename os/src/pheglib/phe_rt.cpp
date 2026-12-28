// Copyright The Phorepoc Authors
// SPDX-License-Identifier: BSD-2-Clause
//
// phe_rt.cpp -- what the C++ runtime's helper archive (cxxrt, libcxxrt) expects the image it is linked into to provide: the kernel's random numbers
// for arc4random and getentropy, and a line in the log when an allocation fails. Every image that links that archive has this source in its mmp;
// ph_oom_report is a weak name there, and the LP64 link gives a weak name without a definition a body that panics.
#include <e32std.h>
#include <e32math.h>
#include <e32debug.h>
#include <stddef.h>

extern "C" unsigned ph_random32(void)
	{
	return (unsigned)Math::Random();
	}

extern "C" void ph_random_bytes(void* aBuf, unsigned aLen)
	{
	TUint8* p = static_cast<TUint8*>(aBuf);
	while (aLen)
		{
		const TInt n = aLen > 0x4000 ? 0x4000 : (TInt)aLen;
		TPtr8 d(p, n, n);
		Math::Random(d);
		p += n;
		aLen -= n;
		}
	}

extern "C" void ph_oom_report(size_t aSize)
	{
	TInt biggest = 0;
	const TInt free = User::Available(biggest);
	RDebug::Printf("[phe_rt] an allocation of %u bytes failed: %d bytes free in the heap, the largest piece %d", (unsigned)aSize, free, biggest);
	}
