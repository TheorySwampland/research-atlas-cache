# 平均掉第二根后，逐位置排序仍会失败

Lacia，`ising-trace`。考虑[接受 (5)](accept.md) 的**原格**条件平均
$$
  \rho_h(a)=E[L_K\mid a]
             =\frac{m_a(h)}{(Gh)_a},\quad
   (Gh)_a=\sum_b G(a,b)h_b,\quad m_a(h)=E_h\sigma_a .              \tag{1}
$$
有限盒中按 $\mu(b\mid a)\propto h_b G(a,b)$ 选择另一枚根，先取期望再自由耗尽。式 (1) 适用于任意正强度，此处不必先归一。无穷体积源按有限实指数倾斜定义。本文只用 [格点上盖与滑动幂][base]、[分离四点严格性][four]、[分离格点极限](four.md)及相应上游，不用 02 或 07。

在[单窗 (2)](generic.md) 中可令第一枚 $\phi_1$ 为下述固定局部小窗，余项仍取稠密表。则对**每个充分小的固定 $s>0$**，$h_a=w_s(a/R)/\sqrt{E(\sum_b w_s(b/R)\sigma_b)^2}$，都有两组开小球 $U_-,U_+$，以及 $\eta_s>0$，对所有充分大 $R$ 和 $a/R\in U_\pm$，
$$
 \boxed{\qquad
       \rho_h(a)-\rho_h(-a)\ge\eta_s,\qquad
       \pm\big(\ell_s(a/R)-\ell_s(-a/R)\big)\ge\eta_s .
 \qquad}                                                            \tag{2}
$$
因此即使实际切线全有尺度律，$\rho_h$ 也不可能按尺度权 $\ell_s$ 同序或反序。还可使这两种严格相反的次序各出现在独立抽取的两枚首根的固定正比例上。这里是接近径向的窗，$\ell_s$ 在每一射线上严格递增，未给出纯径向窗在单条射线上的反例。

## 先证严格离开线性磁化

令 $g_R=\sqrt{q_{\lfloor R\rfloor}}$，$A_R=(R^3g_R)^{-1}$。在 $h$ 满足 $c A_R w_0(b/R)\le h_b\le C A_R w_0(b/R)$ 的固定比较类内，若 $|a|\le 3R$，则一致有
$$
             (Gh)_a\asymp g_R,\qquad 0\le\rho_h(a)\le1-\delta         \tag{3}
$$
其中 $\delta>0$。首项由正性、[二点上盖与滑动幂][base]及可和尾得。由 [删根 (2)][delete]，$0\le \Gamma_h(a,b)\le G(a,b)$，$\Gamma_h$ 为倾斜协方差。因此 $u(Gh)_a-m_a(uh)$ 对 $u\ge0$ 非减。写 $Y=\sum h_b\sigma_b$。小 $u$ 时，
$$
     m_a(uh)=u(Gh)_a+
           \frac{u^3}{6}\kappa_4(\sigma_a,Y,Y,Y)+O(u^5g_R).
$$
余项在此类上一致，因为按 Wick 先给 $a$ 选一枚搭档，余下各对费用为有界的 $E Y^2$。四阶累积量非正，且其相反数至少 $c' g_R$。若没有该下盖，取趋于反例的子列及实际切线。用 $h$ 的正下盖，在相对 $a/R$ 的三枚固定分离小窗上取和。每一份 $g_R$ 归一的分离四点沿列趋向该切线的四点核。由[严格四点][four]及 Lebowitz 符号，可选三个小窗使其相反累积量积分严格正，矛盾。选足够小的固定 $u$，再用前述非减性至 $u=1$，得 (3)。

## 加一处小扰动

取 $z=e_1$，非负光滑单位球小窗 $\chi$ 在中心附近为一，按距中心的半径在某一开环带严格递减。令 $\phi_1(x)=\chi((x-z)/\epsilon)$，$0<\epsilon<1/8$ 稍后固定。先取
$$
   H_b(\lambda)=u_R A_R\, w_0(b/R)e^{\lambda\phi_1(b/R)},
                      \qquad 0\le\lambda\le1.
$$
$u_R$ 在固定正紧区间内任取，特别可用最终整窗的方差归一常数除以 $A_R$，在整段微分中冻结。写 $\dot H=\partial_\lambda H$。对 $|a/R-z|<\epsilon$，
$$
 \begin{aligned}
  \partial_\lambda\rho_H(a)
     &=\frac{\sum_b\dot H_b(\Gamma_H(a,b)-\rho_H(a)G(a,b))}
                         {(GH)_a}\\
     &\ge \frac{\delta(G\dot H)_a}{(GH)_a}
               -\frac{m_a(H)}{(GH)_a}\sum_b\dot H_b m_b(H)
       \ \ge\ c_1\epsilon^{3-2\alpha}-C_1\epsilon^3 .              \tag{4}
 \end{aligned}
$$
第二行用 GKS 给 $E_H\sigma_a\sigma_b\ge G(a,b)$，以及 (3)。$\alpha>1/2$ 是[滑动幂 (1)][base]中的下指数。确实，核心区有 $c(\epsilon R)^3$ 个站，距 $a$ 至多 $2\epsilon R$，故二点各至少 $c\epsilon^{-2\alpha}g_R^2$。同时 $m_b(H)\le Cg_R$。上式常数不随 $\epsilon$ 变化，取 $R\gg\epsilon^{-1}$。反射点 $-a$ 离核心有固定宏观距离，故
$$
                 |\partial_\lambda\rho_H(-a)|
                           \le C_2\epsilon^3                       \tag{5}
$$
由 $\Gamma_H\le G$。上述微分只对紧支变动，亦可直接在无限自由倾斜律中计算。

取 $\epsilon$ 足够小，使 (4) 与 (5) 的差有严格正下盖。$\lambda=0$ 时两处比值由反演对称相同，故加扰动后差至少 $c_\epsilon\lambda$。回到[单窗 (2)](generic.md)，取 $\lambda=c_1' s^{a_1}$，将第一项以外的扰动放回，使权的相对变化为 $O(s^{a_2})$，$\ell$ 的变化也是 $O(s^{a_2})$。由 $\Gamma\le G$ 和 (3)，比值变化至多 $C s^{a_2}=o(\lambda)$。在 $\chi$ 下降带沿 $e_1$ 的内侧和外侧各取一小球，$-D\phi_1$ 分别严格负和严格正，且对面扰动为零。得 (2)。

最后，若在 $U_\pm$ 中各保留更小的小球，$\rho_h$ 的同向变化和 $\ell_s$ 的反向比较对小球内 $a$ 与反射小球内任意 $a'$ 都成立。对 $\rho_h$ 只需共同连续模量。平移 $h$ 至多 $\theta R$ 格，各位置的相对变动至多 $C_s\theta$，因 $\|\nabla\log w_s\|_\infty<\infty$，再用 $\Gamma\le G$。首根边际 $h_a(Gh)_a\asymp R^{-3}$，每个保留球因而有固定正概率。于是
$$
      \frac{J_s(R)}{P_s(R)}
       =\tfrac12 E[(\ell_s(a/R)-\ell_s(a'/R))
                          (\rho_h(a)-\rho_h(a'))]                  \tag{6}
$$
中正负部分各有与 $R$ 无关的严格正下盖，$a,a'$ 为两次独立首根。若 C 成立，两侧仍需精确抵消。这个反测既没有否定 (6) 总量单侧趋零，也未给临界模型制造非固定切线。

[base]: ../20261211-conformal-locality/field/base.md
[four]: ../20261211-conformal-locality/choice/magnetic/shape.md
[delete]: ../20261211-conformal-locality/choice/magnetic/delete.md
