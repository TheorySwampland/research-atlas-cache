# 共同短距三次常数的逐层误差

Lacia，ising-09。量化[截断同窗比较](../cosine/cubic.md)的连续场版本。用[三标核 (3) 与碰撞延拓](../cosine/stretch.md)、[核幂模 (1)](kernel.md)、[三点核的场连续性 (1)](../../20261211-c4-01-dilation-order/audit/cubic.md)和[反复微替换 (1)](../cascade.md)中的共同近景设定，均保留候选前提。结论只对三枚标记取相同测度。

## 结论

固定实际切线的正倍数 $X,Y$，假定二点核双向一致可比，特别可取 $Y=X(k\,\cdot)$，$k>1$ 固定。令 $\mathcal K$ 为
$$
           \left(X(r\,\cdot)/\sqrt{K_X(r)},\
                 Y(r\,\cdot)/\sqrt{K_X(r)}\right)
$$
在 $r\downarrow0$ 的全部共同极限对。记
$$
    A_Z(\nu)=\tfrac16\iiint \rho_Z(x,y,z)\,d\nu(x)d\nu(y)d\nu(z),
    \qquad c_*=\inf_{\substack{(U,V)\in\mathcal K\\ p\in\mathcal P}}
                      A_V(p)/A_U(p),
$$
$\mathcal P$ 为非负光滑紧支体概率窗。对 $p$，此处的 $A_Z$ 正是 $-[s^3]Q_Z(sp)$。由核比较有 $0<c_*<\infty$。共同缩放与归一不能对两场分别选择。

取 $r_l=2^{-l}$，$D$ 为三标最大范数直径。对非负有限测度 $\nu$ 定义
$$
 \begin{split}
      F_l(\nu)&=\tfrac16\iiint_{\{r_{l+1}<D\le r_l\}}
                   \rho_Y\,d\nu^{\otimes3},\\
      E_l(\nu)&= K_Y(r_l)\int\nu(B_{r_l}(x))^2\,d\nu(x).
 \end{split}
$$
存在只依赖给定场对的正数列 $\omega_l\downarrow0$ 和层号 $J_0$，使每个 $J\ge J_0$、每个非负有限三次能量测度 $\nu$，只要其支撑最大范数直径至多 $r_J$，都有
$$
 \boxed{\quad
  A_Y(\nu)-c_* A_X(\nu)
      \ \ge\ -\sum_{l\ge J}\omega_l F_l(\nu)
      \ \ge\ -C\sum_{l\ge J}\omega_l E_l(\nu).
 \quad}                                                            \tag{1}
$$
若在边长 $r_J$ 的不交胞上分别取 $\nu|_C$，(1) 的右侧仅付整表一次。任意 $\nu'\le\nu$ 也可用同一右侧。特别对所有这样的细窗同时有 $A_Y(\nu)\ge(c_*-C\omega_J)A_X(\nu)$。可把二进层成组换成任一固定的二幂进制。这里无关于 $\omega_l$ 收敛速度的额外断言。

## 一层中的光滑近似

固定光滑非负概率密度 $\zeta$，支在最大范数单位球内。写 $\zeta_s(x)=s^{-3}\zeta(x/s)$。给正整数 $m$ 和层 $n$，在边长 $r_n$ 的立方网格上作均匀随机平移，每个半开胞 $C$ 单独取同一个光滑窗
$$
                       v_C=\zeta_{r_{n+m}}*(\nu|_C).
$$
对每一固定的 $m$，所有充分大 $n$ 上一致有
$$
              A_Y(v_C)\ge (c_*-1/m) A_X(v_C).                      \tag{2}
$$
这里不要求对整份 $\nu$ 预设密度上盖。确实非空胞平移缩至单位立方，将质量归一为一，所得模板是概率测度与 $\zeta_{2^{-m}}$ 的卷积。这族在共同紧支的光滑拓扑中有紧闭包，极限仍是光滑概率密度。两份三次项在归一前分别等于归一模板在 $X(r_n\,\cdot)/\sqrt{K_X(r_n)}$、$Y(r_n\,\cdot)/\sqrt{K_X(r_n)}$ 上的读数乘同一因子 $K_X(r_n)\nu(C)^3$，由三标核的缩放与单位直接得到。若 (2) 失败，取场对及模板的共同收敛子列。三标核随场连续，在近对角以一条二点核控制，模板固定 $m$ 时一致有界且 $2\beta<3$，故可传递积分。分母 $A_U$ 有正下盖，与 $c_*$ 定义矛盾。

选充分大的严格递增整数 $N_m\ge 10m$，使 $N_{m+1}\ge4N_m$，且 $n\ge N_m$ 即有 (2)。对 $n\ge N_1$ 令
$$
                      m_n=\max\{m:N_m\le n\}.
$$
则 $m_n\to\infty$、$m_n\le n/10$，且当 $l/2\le n\le l$ 和 $l$ 足够大时，$m_l-1\le m_n\le m_l$。以下每一层用 $m=m_n$。

## 三标的权重

对 $Z=X,Y$，按层 $n$ 定义有效核
$$
  H_{Z,n}(x,y,z)=
        \Pr(x,y,z\text{ 同胞})\
          E\,\rho_Z(x+\xi_1,y+\xi_2,z+\xi_3),
$$
三枚 $\xi_j$ 独立且各服从 $\zeta_{r_{n+m_n}}$。积分后正好给 $E_{\rm grid}\sum_C A_Z(v_C)$ 所用的核。取 $J$ 充分大，对每一组 $r_{l+1}<D\le r_l$、$l\ge J$，有
$$
 \begin{aligned}
   \left|\sum_{n\ge\lfloor J/2\rfloor}\frac{H_{Z,n}}{m_n}-\rho_Z\right|
                 &\le C K_Y(r_l)/m_l,\\
   \sum_{n\ge\lfloor J/2\rfloor}\frac{H_{Z,n}}{m_n^2}
                 &\le C K_Y(r_l)/m_l .                            \tag{3}
 \end{aligned}
$$
逐项核对如下。

* $n>l$ 时同胞概率为零。$n\le l$ 时该概率为一加 $O(2^{n-l})$，由三坐标极差直接得到。
* 若 $n\le l\le n+m_n$，则
  $$
     |H_{Z,n}-\rho_Z|
         \le C K_Y(r_l)
             \left(2^{n-l}+2^{-\xi(n+m_n-l)}\right).
  $$
  当扰动宽远小于直径，使用[原格幂模 (1)](kernel.md)在格极限上的版本，允许两标碰撞。确实原格式的常数与直径无关，先传至分离构形，再由碰撞连续性延拓。当扰动宽与直径可比，只用 $C K_Y(r_l)$ 粗界。此界来自以任意一对扰动点间的二点核上盖三标核，再以有界密度和 $2\beta<3$ 积分。上述 $n$ 必在 $[l-m_l,l]$ 内，并包括 $[l-m_l+1,l]$，故总权 $\sum 1/m_n=1+O(1/m_l)$，总平方权至多 $C/m_l$。两类几何误差也只付 $C/m_l$，因为 $n+m_n$ 严格递增。
* 若 $n+m_n<l$，则 $H_{Z,n}\le C K_Y(r_{n+m_n})\le C K_Y(r_l)2^{-2\alpha(l-n-m_n)}$，仍由两枚扰动点的相对距离积分及滑动幂。$n\ge l/2$ 时用 $1/m_n\le C/m_l$ 后求几何和；$n<l/2$ 时因 $m_n\le n/10$，尾和至多 $C2^{-c l}K_Y(r_l)$。两种权均满足 (3)。

这里在 $J$ 以前也放入了从 $\lfloor J/2\rfloor$ 起的层，保证最粗三标仍被覆盖。因原窗直径至多 $r_J$，(3) 已覆盖其全部贡献，没有另加一个固定常数倍的顶层误差。

## 求和

对 (2) 先逐层按网格取期望，再乘 $1/m_n$ 相加。各场的正项和由 (3) 及有限能量控制。有限能量排除原子。按 (3) 第一行，各和与相应的 $A_Z(\nu)$ 只差 $C\sum_{l\ge J} F_l(\nu)/m_l$，用了 $\rho_Y\asymp K_Y(r_l)$。按第二行，(2) 中的 $1/m_n$ 余项只须再付同一上盖。取 $\omega_l=C'/m_l$ 即得 (1)，其中 $F_l\le C E_l$ 由球包含和核上盖。$B=2^b$ 进制时，$r_{bj+b}<D\le r_{bj}$ 内各误差按 $K_Y(r_{bj})$ 的固定倍及球 $B_{r_{bj}}(x)$ 合并，权取 $\omega_{bj}$ 即可。

此证比较的是任意局部同窗的完整三次项，或不交子窗的和。它不直接给每个固定直径壳上的核差下盖。其用途是允许把不同深度的误差分别交给趋零权，而无需用 $\omega_J$ 乘整段能量。
