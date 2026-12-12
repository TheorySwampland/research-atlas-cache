# 一个非零动量处的谱消失对小尺度的限制

**条件定理。** 在[接触矩阵](contact.md)、[周期源](period.md)、[定频探针](frequency.md)、[磁谱](spectrum.md)、[标量上盖](scalar.md)及其候选前提下。仍固定任一实际归一切线 $X$，$g(1)=1$，$a(t)=2\pi\int_0^t r g(r)^2dr$。下文 $\omega$ 为水平频率，$p_X$ 指常面源每面积压强。设 $N=(1-\Pi_{\mathcal M})V$，以 $n_X$ 表示 $N$ 的水平谱密度，$c_X$ 为磁谱密度，$v_X=1+\tfrac12(\omega\cdot\nabla)\log c_X$。令
$$
           D_X(b)=k_2(X)-2b h(X)+b^2
                  =k_2(X)-h(X)^2+(h(X)-b)^2\ge0 .
$$

## 结论

$n_X$ 在 $\omega\ne0$ 有连续径向版本，$n_X/c_X$ 在每个固定频环有统一的 Hölder 模。存在一致的 $\gamma>0$，对 $0<t|\omega|\le1$，
$$
 \boxed{\qquad
        \frac{n_X(\omega)}{a_X(t)}
            \ \ge\ D_{X_{[t]}}(v_X(\omega))-C(t|\omega|)^\gamma .
 \qquad}                                                         \tag{1}
$$
下面的零点均取此版本。若有 $n_X(\omega_0)=0$，$r_0=|\omega_0|>0$，写 $\lambda=v_X(\omega_0)$，则
$$
 \boxed{\begin{aligned}
   &D_{X_{[t]}}(\lambda)\le C(tr_0)^\gamma && (0<tr_0\le1),\\
   &\alpha\le\lambda\le\beta,\qquad
     \lim_{T\to\infty}\frac{T p'_X(T)}{p_X(T)}
                         =\frac{2}{2-\lambda},\qquad
     \lim_{t\downarrow0}\frac{\log g_X(t)}{\log(1/t)}=\lambda .
 \end{aligned}}                                                   \tag{2}
$$
特别 $p_X$ 在正无穷处正则变化。同一切线的全部非零半径零点必须有同一个 $v_X$ 值。若该切线磁二点不是纯幂，零点半径在 $(0,\infty)$ 中局部有限。若 (2) 的任一必要条件对所有 $\lambda\in[\alpha,\beta]$ 均失败，则 $n_X$ 处处正于非零动量。

此外对一切有界非负周期面源 $H$，周期胞 $Q$ 的相应 Fourier 系数满足
$$
 \boxed{\qquad
       [v_{X,H}]_k=\lambda [m_{X,H}]_k
                         \qquad(k\in Q^*,\ |k|=r_0),
 \qquad}                                                         \tag{3}
$$
其中 $Q^*$ 是周期格的对偶格，取 $e^{ik\cdot x}$ 约定。$v_{X,H}$ 是源下 $V$ 均值，$m_{X,H}$ 是源下磁化。对其它频率未证明同式。在 $X_{[t]}$ 上另有零次系数的渐近式，见 (7)。

## 全部接触乘子的连续性

写 $R_1=\xi,R_2=V$。以 $m_X^{ij}(\omega)$ 表示 $\langle R_i(f),(1-P_1)R_j(l)\rangle$ 的乘子，面积 Fourier 测度统一为 $d^2\omega/(2\pi)^2$。先证对每个 $P\ge1$，
$$
  |m_X^{ij}(\omega)-m_X^{ij}(\omega')|
          \le C(1+P)^C|\omega-\omega'|^\gamma
                       \qquad (|\omega|,|\omega'|\le P).           \tag{4}
$$
按[接触稿 (5)–(10)](contact.md)在 $V$ 一侧选二幂 $L\gg1$，截档在 $[1/L,L]$，在各档换成相对高度 $l_0 L^{-2}$。若有 $\xi$ 一侧，将 $\xi$ 换成 $P_{1/L}\xi$。后一步算子误差至多 $C L^{\beta-1}$，用磁两腿非负核的总量及 $(1-P_s)^2\le 1-P_s$。故三种乘子都有 $C L^{-\delta}$ 的本质上确界误差，$\delta=\min(\alpha-1/2,1-\beta)>0$。

在该稿的交叉配对中，将各档的磨光窗统一换成宽 $u=(PL)^{-1}$ 的 $\psi_u$。于是其 Fourier 变换在半径 $P$ 内模至少一半。对档 $d$，换到单位尺度后使用宽 $u/d\le1$ 的小窗。该稿 (7) 所有高矩只需额外支付 $(d/u)^{C_n}$，因为可在绝对值上盖中用小窗的一致范数 $C(d/u)^2$。对 $P_{1/L}\xi(\psi_u)$，用宽 $1/L$ 的参考，磁点高度与参考同阶，水平位置在这一尺度的固定倍内，故由清洁比较，其梯度比值至多 $C g(1/L)$。这是同稿 (7) 的有界版本。于是 (8)–(9) 对所有组合成立，常数只需改为 $C(PL)^C$。用磨光窗的 Fourier 变换除回，近似乘子在半径 $P$ 内有 Hölder 模 $C(PL)^C|\omega-\omega'|^\theta$。由本质上确界逼近和各近似的连续性，它们一致收敛至连续版本。取 $L$ 为 $|\omega-\omega'|^{-\theta'}$ 附近的二幂，$\theta'>0$ 充分小即得 (4)，距离有固定下界时用一致上盖。按[接触稿 (11)](contact.md)，矩阵在零点恰为 $a_X(1)\left(\begin{smallmatrix}1&h(X)\\h(X)&k_2(X)\end{smallmatrix}\right)$。

在 $1\le|\omega|\le2$ 上，$V$ 的平方谱密度可用 $1-P_T$ 的平方型乘子逼近，误差至多 $C e^{-T}$，由 $A\ge|\mathbf p|$ 及标量上盖。后者乘子由时间和长度换元为 $T^2g_X(T)^2 m_{X_{[T]}}^{22}(T\omega)$，故有 $C T^C|\omega-\omega'|^\gamma$ 的连续模，$T\ge1$。取 $T$ 为距倒数的对数加一，必要时再缩小指数。减去 $v_X^2 c_X$ 即得 $n_X$ 的结论，因磁谱在单位环带光滑且有统一正下界。其它环带由换元得到。此处只在避零环带对未乘 $1-P_T$ 的密度使用谱锥指数逼近。

## 单频下界

对 $N(f)=V(f)-\xi(v_X(D_{\rm hor})f)$，插入 $1-P_t$ 后的乘子在 $\omega\ne0$ 连续，由非负算子序至多 $n_X(\omega)$。固定频率处，其值为
$$
    t^2g_X(t)^2\,(-v_X(\omega),1)\,
          m_{X_{[t]}}(t\omega)\,(-v_X(\omega),1)^{\mathsf T}.
$$
这一步允许直接用点值，因为相应的几乎处处不等式已经有连续版本。由 (4) 在半径一取零点值代替后除以 $a_X(t)$，误差至多 $C(t|\omega|)^\gamma$。得 (1) 及 (2) 首式，且对任何零点 $v_X(\omega_0)=\lim_{t\downarrow0}h(X_{[t]})$。若各零点半径有正有限聚点，径向实解析性迫使 $v_X$ 恒定，积分径向方程并作二维 Fourier 反演，磁二点为纯幂。

## 从短时幂到常源压强

先把[周期源稿 (3)](period.md)写成带误差的形式。设 $Y$ 为任一实际归一切线，$|b|\le C_0$，$H_*$ 支在该稿的小固定盘 $B$，$Z_*=e^{\xi_Y(H_*)}/E e^{\xi_Y(H_*)}$，$H_*\ge0$，$\chi$ 为固定光滑紧支窗且在 $B$ 邻域恒一。则
$$
 \left|\int\chi(x)(v_{Y,H_*}(x)-b\,m_{Y,H_*}(x))d^2x\right|
                  \le C\big(1+\|Z_*\|_2\sqrt{D_Y(b)}\big).          \tag{5}
$$
确实同稿 (4) 所用的核在有界片上的积分至多 $C\|Z_*\|_2^2$，远区一致有界，故 (4) 右侧可取 $C\|Z_*\|_2$。其 (5) 的极限绝对值上盖相应为 $C\sqrt{D_Y(b)}\|Z_*\|_2$，这里可先用上极限。其余共同远尾和正高度项都只用有界 $b$。得 (5)。

令 $Y=X_{[Lt]}$，其中 $L\gg1,\ Ltr_0\le1$，取 $G=g_Y(1/L)=1/g_{X_{[t]}}(L)\ge c L^\alpha$。在 $Y$ 上用 $H_*(x)=L^2G^{-1}\mathbf1_B(x)H(Lx)$，$H$ 为固定非负有界周期源。由[面积压强 (2)–(3)](pressure.md)或换回 $X_{[t]}$，有 $\|Z_*\|_2\le\exp(C_H L^2)$。后一算法在边长 $O(L)$ 的窗口对固定强度两倍上盖使用压强界即可。将 (5) 除以 $G$。按[正源稿 (4)–(6)](profile.md)，积分左边在取绝对值前等于
$$
           |B|\,[v_{X_{[t]},H}-b\,m_{X_{[t]},H}]_0
                                      +O_H(L^{-\eta}) .             \tag{6}
$$
说明统一幂。在距 $\partial B$ 至少 $L^{-1/2}$ 处，换回 $X_{[t]}$ 时源到截断边界有 $\sqrt L$ 的间距，故外部趋零，内部与周期响应一致，都有统一幂误差。边带直接用统一上盖。周期平均按整胞求和，费用 $O_H(L^{-1})$。故 $\eta>0$。该估计对常强度 $H\equiv u$ 一致于 $u$ 的任一有界区间，只需用共同强度上盖。

若有谱零点，取 $b=\lambda$。由 (2) 首式，(5) 右边除以 $G$ 后至多 $C_H L^{-\alpha}(1+e^{C_H L^2}(Ltr_0)^{\gamma/2})$。取 $L=c_H\sqrt{\log(1/(tr_0))}$，$c_H$ 固定充分小，即得
$$
        |[v_{X_{[t]},H}-\lambda m_{X_{[t]},H}]_0|
                     \le C_H [\log(1/(tr_0))]^{-\eta'}
                               \quad(tr_0\downarrow0)              \tag{7}
$$
某个 $\eta'>0$。这一步未假设 $X_{[t]}$ 必收敛。

取 $H=1$。常源磁化 $m_{X_{[t]}}(1)\asymp1$。按正源稿 (1) 及压强的长度换元，
$$
   2\left(1-\frac{p_X(T)}{T p_X'(T)}\right)
         =\frac{v_{X_{[t]}}(1)}{m_{X_{[t]}}(1)}
           \longrightarrow\lambda,\qquad T=1/(t^2 g_X(t)).
$$
所有充分大的 $T$ 都可取到且相应 $t\to0$，由连续性及滑动幂。比值有严格内界，故 $0<\lambda<1$，得到 (2) 的压强极限。对数积分给 $p_X(aT)/p_X(T)\to a^{2/(2-\lambda)}$ 对各 $a>0$，以及 $\log p_X(T)/\log T\to2/(2-\lambda)$。因 $p_X(T)\asymp t^{-2}$，解出 (2) 的磁指数极限。与滑动上下幂比较给 $\alpha\le\lambda\le\beta$。

## 零点本身的周期测试

对固定非负有界紧支源 $J$，$F= e^{\xi(J)}/E e^{\xi(J)}$ 的中心化平移谱密度在各避零频环有局部有界版本。可按 05 [一阶稿 (9) 前](../../20261211-ising-c4-05/regression/drift.md)的大间距切面法，对相关函数在远区作任意三次导数，费用 $O_J(|x|^{-3})$。确实 $F$ 在二次空间且只读固定紧片，保持两端平面方向不变，用谱锥取导数即可。近处无须求导，在相关函数上乘紧支截断后 Fourier 变换连续有界。对远处项取三阶分布导数，额外截断导数只在固定环上，故远处项在避零环带也有连续有界密度。

于是 $\langle (V-b\xi)(x),F\rangle$ 的水平 Fourier 变换在频率 $\omega$ 附近几乎处处受
$$
          C_{J,\omega}\sqrt{n_X(p)+(v_X(p)-b)^2c_X(p)}
$$
上盖，由谱矩阵正性。左侧就是 $v_{X,J}(x)-b m_{X,J}(x)$ 的变换，在避零处有连续版本，见[定频稿 (2)–(3)](frequency.md)的远环上盖。因此 $b=\lambda$ 时，它在 $|k|=r_0$ 处都等于零。

固定对偶格中的这样一个 $k$，将 $H$ 截在大边长 $L$ 的圆盘或方片 $B_L$，记 $J=H\mathbf1_{B_L}$。上述消失给
$$
       \int e^{-ik\cdot x}(v_{X,J}(x)-\lambda m_{X,J}(x))\,d^2x=0,
$$
无穷远用平滑二幂档。除以 $|B_L|$，内部按 (6) 的近边带和周期平均证明趋于 (3) 两侧之差。外部在 $|x|\le C L$ 内也同样趋零。对 $r\gg L$ 的环，按[定频稿 (2)–(3)](frequency.md)以 $L$ 换单位，两个均值在主项中有 $C g(r)^2/g(L)$ 上盖，主项的一次导数再除 $r$。余项上盖为 $C (L/r)g(r)^2/g(L)$。在主项按 $k$ 作一次分部积分，故全部远环积分总费用
$$
      C (L+|k|^{-1})\sum_{r\gtrsim L\ {\rm 二幂}}
                   r g(r)^2/g(L)
               \le C (L+|k|^{-1})L g(L)=o_k(L^2).
$$
这给 (3)。此结论没有把对所有周期源的一圈 Fourier 关系扩大成所有频率的关系。
