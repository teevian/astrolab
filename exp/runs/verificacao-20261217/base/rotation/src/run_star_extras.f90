! Solar surface torque following the saturated Kawaler/Bouvier law.
! Angular momentum is removed from the outer convection zone, not the core.
module run_star_extras
  use star_lib
  use star_def
  use const_def
  use math_lib
  implicit none
contains
#define extras_controls standard_extras_controls
#include "standard_run_star_extras.inc"
#undef extras_controls

  subroutine extras_controls(id, ierr)
    integer, intent(in) :: id
    integer, intent(out) :: ierr
    type(star_info), pointer :: s
    call standard_extras_controls(id, ierr)
    if (ierr /= 0) return
    call star_ptr(id, s, ierr)
    if (ierr /= 0) return
    s% other_torque => wind_torque
  end subroutine extras_controls

  subroutine wind_torque(id, ierr)
    integer, intent(in) :: id
    integer, intent(out) :: ierr
    type(star_info), pointer :: s
    integer :: k, j, bottom, top, lo, hi
    real(dp) :: inertia, omega, omega_sat, torque, envelope_mass, region_mass

    call star_ptr(id, s, ierr)
    if (ierr /= 0) return
    s% extra_jdot(:) = 0d0
    s% extra_omegadot(:) = 0d0
    if (.not. s% rotation_flag) return

    ! Find the most massive surface-connected convection region. A very
    ! thin ionization zone can be split from the main envelope by a few cells.
    bottom = 0
    top = 0
    envelope_mass = 0d0
    do j = 1, s% num_mixing_regions
      if (s% mixing_region_type(j) /= convective_mixing) cycle
      lo = s% mixing_region_top(j)
      hi = s% mixing_region_bottom(j)
      if (s% m(lo) < 0.95d0*s% mstar) cycle
      region_mass = sum(s% dm_bar(lo:hi))
      if (region_mass <= envelope_mass) cycle
      envelope_mass = region_mass
      top = lo
      bottom = hi
    end do
    if (bottom < 1) return
    inertia = 0d0
    omega = 0d0
    do k = 1, bottom
      inertia = inertia + s% dm_bar(k)*s% i_rot(k)% val
      omega = omega + s% dm_bar(k)*s% j_rot(k)
    end do
    if (inertia <= 0d0) return
    omega = omega/inertia
    omega_sat = s% x_ctrl(2)*2.86d-6
    torque = -s% x_ctrl(1)*omega*min(abs(omega),omega_sat)**2 &
      *sqrt((s% photosphere_r)/(s% mstar/Msun))

    ! Sum dm_bar*extra_jdot = torque, in g cm^2 s^-2.
    ! A uniform angular deceleration in the envelope avoids a surface-cell impulse.
    do k = 1, bottom
      s% extra_jdot(k) = torque*s% i_rot(k)% val/inertia
    end do
  end subroutine wind_torque
end module run_star_extras
