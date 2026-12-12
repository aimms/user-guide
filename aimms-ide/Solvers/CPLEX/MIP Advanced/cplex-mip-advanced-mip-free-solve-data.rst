.. _option-CPLEX-mip_free_solve_data:


MIP Free Solve Data
===================

.. meta::
   :description: Free the memory of the CPLEX MIP search before solving the postsolve LP of a MIP model, to reduce the memory use of large models.
   :keywords: CPLEX, MIP, memory, branch-and-bound tree, postsolve, solution pool, out of memory

:Type:	Selection
:Range:	The settings listed below
:Default:	No

With this option you can reduce the memory use of a MIP solve. If it is set to 'Yes', CPLEX frees the data of the MIP search, such as the branch-and-bound tree, the presolved model, the cuts and the solution pool, before aimms solves the postsolve LP. Possible values are:

    *	No (*keep the data of the MIP search*)
    *	Yes (*free the data of the MIP search before the postsolve*)

This option only has effect if aimms solves a postsolve LP after the MIP solve, for example when the general solvers option **MIP Calculate Sensitivity Information** is switched on. aimms then shows the remark "CPLEX: freed MIP solve data before postsolve (N open nodes); process memory X Mb -> Y Mb."

**Note**

*	A next solve of the same generated mathematical program starts a new search instead of continuing the previous one.
*	The solution pool is no longer available after the solve.
*	The Kappa attributes and the attributes of individual objectives of a multi-objective model cannot be retrieved with :aimms:func:`GMP::Instance::GetAttributeValue` after the solve.
*	This option is only available for CPLEX 22.1.

**Learn more about**

*	:doc:`../../../Aimms/Options/Solvers General/Postsolve/Postsolve_-_MIP_Calculate_Sensitivity_Info`
