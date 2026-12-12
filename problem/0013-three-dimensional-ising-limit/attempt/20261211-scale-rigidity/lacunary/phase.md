# 不同半径首态的混合径向谱

采用 07 [首态解析性 (2)][power]、[水平乘子 (2)–(3)][profile]、10 [精确通量 (1)–(3)][envelope]、主端[水平管 (1)–(3)](../sphere/tube.md)与本支[径向谱](profile.md)的候选输入。不假设首谱恒定。固定一枚实际切线 $X$，在其真面空间中改变单位首态的半径 $r$。以下每枚向量都在 $X$ 自身的单位中作 Fourier 变换，$p$ 始终表示 $|\mathbf P_X|$。内积对第二槽线性。

## 共同标架的径向向量

记 $r\mapsto v_r,\lambda_r$ 是 $B_r=rA+Q/r$ 的去常数首态及其谱点，实半径上取单位递增向量。由[首态解析稿][power]所用的 Riesz 投影，在 $\mathbb R_{>0}$ 任意给定紧段的共同小复邻域 $\mathcal O$ 有取这些实值的解析延拓 $v_z,\lambda_z$。向量在共同型域内解析，由预解式两侧的半阶图界。可取 $\Re z,\Re\lambda_z$ 共同离零且一切常数对 $X$ 一致。

用 $F_z=\widehat{D v_z}$，将角变量连同标记内变量合成一个 Hilbert 空间，径向测度为 $p\,dp$。按 10 的规范取
$$
 \begin{aligned}
    (p U_z')'&=(z^2 p-z\lambda_z)U_z,\qquad
    U_z(p)=e^{-zp}(zp)^{\delta_z}(1+O(1/p)),
                                      &\delta_z&=(\lambda_z-1)/2,\\
    Z_z(p)&=F_z(p)/U_z(p),\qquad
    M_{wz}(p)=\langle Z_w(p),Z_z(p)\rangle
                                      &&(p\ge p_0).
 \end{aligned}
$$
取右半平面的对数。所有撇号均对 $p$ 求导。$U_z$ 在共同尾部无零，关于 $z$ 解析。确实令 $U_z=e^{-zp}(zp)^{\delta_z}u_z$，则
$$
       u_z(p)=1-\delta_z^2\int_p^\infty e^{2zt}t^{-\lambda_z}
                   \int_t^\infty e^{-2zq}q^{\lambda_z-2}u_z(q)\,dq\,dt.
$$
右端积分算子上确界范数为 $O(1/p_0)$，与 10 [实参数 (2)][envelope]同证。故 $u_z'=O(1/p^2)$。实半径 $r$ 处 $U_r(p)$ 正是该稿的 $U_{\lambda_r}(rp)$，并有
$$
              M_{rr}(p)=r\,m_{X_{[r]}}(rp).                         \tag{1}
$$
这里 $m$ 为 10 所取的非增密度。确实 $A_{X_{[r]}}=rA_X$，$p_{X_{[r]}}=rp_X$，换元 $A$ 加权的径向测度即得 (1)。

## 结论

对 $\mathcal O$ 内任意 $w,z$，有
$$
 \boxed{\begin{aligned}
   &\sup_{p\ge p_0}\|Z_z(p)\|\le C,\qquad
                 M_{wz}(\infty)=\lim_{p\to\infty}M_{wz}(p)
                                     \quad\text{存在},\\
   &\int_P^\infty |M_{rt}'(p)|\,dp\\
   &\qquad\le C
      \sqrt{\big[M_{rr}(P)-M_{rr}(\infty)\big]
                    \big[M_{tt}(P)-M_{tt}(\infty)\big]}
                  \qquad(r,t\text{ 实},\ P\ge p_0).
 \end{aligned}}                                                     \tag{2}
$$
极限核 $M_{wz}(\infty)$ 正定，按 $(\bar w,z)$ 联合全纯，取限在每个内紧集上一致，亦可在该集对任意固定阶半径导数取限。这里的收敛适用于固定 $X$，没有主张不同切线间的统一速度。$M_{wz}(\infty)$ 可能全零。(1)–(2) 说明在同一条伸缩轨道上，$m_{X_{[r]}}(\infty)$ 是实解析函数，其零点或者离散或者填满整条轨道。

## 两半径的精确通量

在去常数空间取梯度极分解 $D=\mathcal U A^{1/2}$。$\mathcal U$ 交织平移，$\mathcal U(p/A)\mathcal U^*$ 在标记 Fourier 空间是逐动量的正收缩，按半径分解记为 $\Pi_p$。在 $p>0$ 上
$$
      \langle v_w,\mathbf1_{p\in dp}v_z\rangle
                  =\langle F_w(p),\Pi_p F_z(p)\rangle\,dp.
$$
等式用径向测度中的因子 $p$。令 $\varphi$ 为角变量，在固定标架中求导。记
$$
 \begin{aligned}
       E_{wz}&=\langle Z_w',Z_z'\rangle+
                    p^{-2}\langle\partial_\varphi Z_w,\partial_\varphi Z_z\rangle,
                &L_{wz}&=\langle Z_w,(1-\Pi_p)Z_z\rangle,\\
       T_{wz}&=\langle Z_w,Z_z'\rangle,
                &\sigma_z&=pU_z^2 .
 \end{aligned}
$$
有正半轴尾部的分布恒等式
$$
 \boxed{\quad
      (\sigma_z T_{wz})'
          =\sigma_z\left(E_{wz}+\frac{z\lambda_z}{p}L_{wz}\right).
       \quad}                                                       \tag{3}
$$
注意系数只使用第二槽的半径。确实以 $\eta(p)\overline{U_z(p)}\,v_w/U_w(p)$ 作第一槽测试，$\eta$ 实光滑紧支于 $(p_0,\infty)$。代入 $(Q+z^2 A-z\lambda_z)v_z=0$。两个梯度的径向部分展开，所有含 $U_z'$ 的项积分后由 $U_z$ 的方程消去，只余
$$
     \int \sigma_z(\eta' T_{wz}+\eta E_{wz})\,dp
                   +\int \eta z\lambda_z U_z^2 L_{wz}\,dp=0.
$$
角度项直接在 $E_{wz}$ 内。所用乘子有紧支，保持最大型域。$Z_z$ 在正紧段上径向一阶 Sobolev，逐半径取连续版本。

## 复半径的共同有界性

先证明
$$
    \int_P^{2P} \|Z_z\|^2\,dp\le C P,\qquad
    \int_P^{2P} E_{zz}\,dp\le C\qquad(P\ge p_0).                    \tag{4}
$$
令 $a=\Re z,\ 0<h<1$。将主端[水平管 (1)](../sphere/tube.md)的本征式先除以 $z$ 再取实部，同一计算允许右端的系数为 $\Re\lambda_z$。记 $G_h=e^{zhp}F_z$，则
$$
       \frac a{|z|^2}\|\nabla G_h\|^2+
          a(1-h^2)\|G_h\|^2
           =(\Re\lambda_z)\|e^{zhp}v_z\|^2
           \le C\left(\frac{1+h}{1-h}\right)^{\Re\lambda_z}.
$$
截断及去截断同该稿 (2)。取 $h=1-1/P$。在 $[P,2P]$ 上 $|e^{zhp} U_z|\asymp P^{(\Re\lambda_z-1)/2}$，其对数导数为 $O(1/P)$，代入 $G_h$ 的两份上盖即得 (4)。

在 (3) 的同槽中展开 $\sigma_z'/\sigma_z=-2z+\lambda_z/p+O(p^{-2})$，再除以 $z$ 取实部。因 $M_{zz}'=2\Re T_{zz}$，
$$
    \left(\Re\frac{T_{zz}}z-M_{zz}\right)'
       =(\Re z^{-1}) E_{zz}+
          \frac{\Re\lambda_z}{p} L_{zz}+O(|T_{zz}|/p).
$$
最后一项由 (4) 和 Cauchy 在每段 $[P,2P]$ 耗 $O(P^{-1/2})$，可和。每一段均可选一点使 $M_{zz}\le C,\ E_{zz}\le C/P$，在那里 $|T_{zz}|\le C/\sqrt P$。从首段这样一点积到任意晚段的相应点，连同首段 $L_{zz}\le M_{zz}$，得
$$
                  \int_{p_0}^\infty (E_{zz}+L_{zz}/p)\,dp\le C .
                                                                    \tag{5}
$$

## 积分及尾变差

由 (3) 及 (5)，
$$
 \boxed{\quad
      T_{wz}(p)
         =-\int_p^\infty
           \frac{\sigma_z(q)}{\sigma_z(p)}
                \left(E_{wz}(q)+\frac{z\lambda_z}{q} L_{wz}(q)\right)dq .
       \quad}                                                       \tag{6}
$$
确实 $\sigma_z T_{wz}$ 沿一列好点趋零，可将 (4) 用在两槽同时选点。核绝对值至多 $C e^{-c(q-p)}$，且在 $q-p\le1$ 时有共同正下盖。于是 (5)、Fubini 与 Gram 型 Cauchy 给 $T_{wz}$ 一致一次可积，$M_{wz}'=T_{wz}+\overline{T_{zw}}$。这给出极限存在及 (2) 的一致上盖。实同槽时 (6) 全部同号，故
$$
       M_{rr}(P)-M_{rr}(\infty)
          \asymp\int_P^\infty \min(1,q-P)
                         (E_{rr}(q)+L_{rr}(q)/q)\,dq.
$$
对 (6) 两种次序先取绝对值再按 $p\in[P,\infty)$ 积分，用相同权的 Cauchy 证明 (2) 末行。对每一固定 $p$，$Z_z(p)$ 关于 $z$ 全纯，由共同型域解析与径向 Sobolev 点值。故 $M_{wz}(p)$ 按 $(\bar w,z)$ 联合全纯，由一致有界、逐点极限及内紧集 Cauchy 估计给所述局部一致收敛。

## 用虚移读出相同的相位

令 $s\downarrow0$，
$$
       W_s(z)=s^{\lambda_z/2-1/4} e^{(1-s)zP_X}v_z .
$$
有
$$
 \boxed{\quad
       \lim_{s\downarrow0}\langle W_s(w),W_s(z)\rangle
       =
       \frac{\Gamma((\overline{\lambda_w}+\lambda_z-1)/2)
                      \bar w^{\overline{\delta_w}}z^{\delta_z}}
              {\sqrt{2\pi}\,(\bar w+z)^{(\overline{\lambda_w}+\lambda_z)/2}}
                      M_{wz}(\infty).
       \quad}                                                       \tag{7}
$$
可将 $\mathcal O$ 略缩小，使 $\Re\lambda_z>1$ 一致。$W_s$ 全纯且共同有界，按上述改用 $\Re\lambda_z$ 的[水平管 (3)](../sphere/tube.md)，因此只需对正实 $w,z$ 验证。去掉 $p<p_0$ 的趋零项，角积分给
$$
 s^\mu\int_{p_0}^\infty I_0((1-s)(w+z)p) U_w(p)U_z(p)
                  [M_{wz}(p)-L_{wz}(p)]\,dp,\qquad
        \mu=(\lambda_w+\lambda_z-1)/2 .
$$
由 $I_0(t)\sim e^t/\sqrt{2\pi t}$，方括号前的权等于
$$
      (1+o(1))\frac{w^{\delta_w} z^{\delta_z}}
                              {\sqrt{2\pi(w+z)}}
                   (sp)^\mu e^{-s(w+z)p}\frac{dp}{p}
$$
在 $p\to\infty,s\to0$ 时成立。$L_{wz}$ 项用 (5) 的 $dp/p$ 可积性趋零，另一项令 $x=sp$ 后用有界收敛及 Gamma 积分即可。这只给最外层上盖的相位，若对角极限为零，仍未辨认真实主项。

[power]: ../../20261211-ising-c4-07-radial-comparison/ground/power.md
[profile]: ../../20261211-ising-c4-07-radial-comparison/review-heat/profile.md
[envelope]: ../../20261211-ising-c4-10-replica-coupling/orbit/envelope.md
