// Copyright The Phorepoc Authors
// SPDX-License-Identifier: BSD-2-Clause
//
// phe_new.cpp -- the program's own operator new and delete, on the heap of the calling thread. (The build adds the system's source file for these
// to a program that has none: registry key own_new.) "new (ELeave)", "new (address)" and the forms of CBase are inline functions of the system's headers.
#include <e32std.h>

typedef __SIZE_TYPE__ PheSize;

void* operator new(PheSize n) __NO_THROW { return User::Alloc((TInt) n); }
void* operator new[](PheSize n) __NO_THROW { return User::Alloc((TInt) n); }
void operator delete(void* p) __NO_THROW { User::Free(p); }
void operator delete[](void* p) __NO_THROW { User::Free(p); }
