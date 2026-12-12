# 二次位置权的标记势与对数发散

**条件定理。** 用[远端合并 (1)–(6)](far.md)、[单环 (1)–(3)](annulus.md)、[逐槽修正](velocity.md)、[位置损失 (1)–(3)](loss.md)、07 [标记传递](../../20261211-ising-c4-07-radial-comparison/shell/transfer.md)中的物理梯度及 t13s [单面传递、谱锥](../../20261211-tangent-uniqueness/fk/single.md)。本页不需标记半群的交织，另见本端[联合入域](../mirror/domain.md)。所用各项仍是候选。以下 $X$ 是任一实际切线，$g(1)=1$。

取一枚固定正磁参考 $H$，记 $Q=M_1^H,M=M_2^H$，$k$ 为同一参考下的两点核。标记空间为 $\mathscr E=L^2(\pi M)$，物理梯度 $D$ 满足 $D^*D=A$，$\Pi$ 为闭梯度张成的正交投影。对任意面二次读数 $Y$，若均值零且 $A^{-1/2}Y$ 二次可积，写
$$
              \mathcal G Y=(D A^{-1/2})A^{-1/2}Y.
$$
括号内为梯度极分解的等距部分，故 $\mathcal G Y$ 是 $D^* v=Y$ 的最小范数解。不要求 $A^{-1}Y$ 存在。令 $\chi$ 是[逐槽稿](velocity.md)的环分割，$q(z)=|z|^2\chi(z)$，$q_{d,x}(y)=d^2 q((y-x)/d)$。$f$ 取实光滑紧支窗。定义
$$
       R_d(f)(y)=\int q_{d,x}(y) f(x) k(x,y)Q(dx),\qquad
       V_d(f)=V_d^q(f).
$$
$R_d$ 只是标记空间中的一个向量，未先作标量预测。

## 结论

对任意 $d>0$，
$$
 \boxed{\qquad
   R_d(f)\in\operatorname{Dom}D^*,\qquad
       D^*R_d(f)=V_d(f),\qquad
        \Pi R_d(f)=\mathcal G V_d(f).
 \qquad}                                                           \tag{1}
$$
若 $f$ 非负非零，则两端均有双侧界
$$
 \boxed{\begin{array}{c|cc}
       & d\downarrow0 & d\to\infty\\ \hline
       \|R_d(f)\|_{\mathscr E}
                     &\asymp_f d^{3/2}g(d)&\asymp_f 1\\
       \|\Pi R_d(f)\|_{\mathscr E}
                     &\asymp_f d^{3/2}g(d)&\asymp_f \sqrt d\,g(d).
 \end{array}}                                                      \tag{2}
$$
各上盖对有号 $f$ 也成立。因 $\alpha>1/2$，
$$
 \boxed{\begin{aligned}
       &\sum_{d=2^j,\ j\in\mathbb Z} \Pi R_d(f)=\mathcal G V(f)
                    \qquad\text{于 }\mathscr E\text{ 绝对收敛},\\
       &G(f):=\mathcal G\xi(f)
                     =\int_0^\infty D P_t\xi(f)\,dt
                    \qquad\text{于 }\mathscr E\text{ 绝对收敛}.
 \end{aligned}}                                                     \tag{3}
$$
因此[非线性谱判据](spectrum.md)变成投影后的一枚标记势与一枚物理格林势的比较。对固定非零 $f$，若 $\mathcal G V(f)$ 属于所有 $G(h)$ 的闭线性张成，则 $X$ 有尺度律。这个充分条件是单一切线上的，见最后一节。

未投影的和有不同的行为。记
$$
        R_{\le L}(f)=\sum_{d=2^j\le L} R_d(f),\qquad
        \ell_X(f,h)=\iint f(x)h(z)\ell_X(|x-z|)\,d^2x\,d^2z .
$$
对任意两枚实光滑紧支窗，$L\to\infty$ 时
$$
 \boxed{\quad
 \langle R_{\le L}(f),R_{\le L}(h)\rangle
      =2\pi \ell_X(f,h)\int_1^L r^6 j_X^\circ(r)\frac{dr}{r}
                 +O_{f,h}(1).
 \quad}                                                            \tag{4}
$$
两端均换成 $(I-\Pi)R_{\le L}$ 时完全相同。此式可与 03 [固定正高度远能量 (2)](../../20261211-ising-c4-03-even-channel/plane/energy.md)比较。这里的两枚磁腿已先取**零高度双法向入口**，故系数须在两份一次标记的乘积上定标。特别 $f=h\ge0$ 且非零时，范数平方随 $\log L$ 发散。不能在整个标记空间里把 $R_{\le L}(f)$ 直接换成 $G(f)$ 的常数倍，即使有尺度律也不行。

## 散度与未投影的范数

令 $L_X(x,z;y)$ 为[远端三位置密度](far.md)。则
$$
    \|R_d(f)\|^2
      =\iiint f(x)f(z) q_{d,x}(y)q_{d,z}(y)
                           L_X(x,z;y)\,d^2x\,d^2z\,d^2y .           \tag{5}
$$
两枚一次标记无原子。由远端稿 (4)，以 $d$ 为长度单位，$|x-y|,|z-y|\asymp d$ 时，
$$
          L_X(x,z;y)\le C d^{-5}g(d)^2
                          \big[1+(d/|x-z|)^\rho\big],
                    \qquad \rho<1 .
$$
故 (5) 有限，先对 $y$ 积分再对 $|x-z|\lesssim d$ 求行和给
$$
             \|R_d(f)\|\le C d^{3/2}g(d)\|f\|_{L^2(d^2x)} .
$$
这里面元提供 $d^4$，两份 $q$ 提供 $d^4$，三位置密度提供 $d^{-5}g(d)^2$。

取任一固定有界紧支正高度读数 $F$，预测为 $u_F$，$D u_F=b_F$。由单环稿定义和能量配对，
$$
 \begin{split}
   \langle V_d(f),u_F\rangle
    &= \lim_{\epsilon\downarrow0}\frac{g(\epsilon)}{\epsilon}
       E\iint f(x)q_{d,x}(y) b_{A_\epsilon^x}(y)b_F(y)\,d^2x\,M(dy)\\
    &= E\iint f(x)q_{d,x}(y) k(x,y)b_F(y)\,Q(dx)M(dy).
 \end{split}
$$
在分离紧片上 $b_{A_\epsilon^x}(y)/\Gamma_\xi(A_\epsilon^x,H)$ 一致趋于 $k(x,y)$，乘回的测度是一次标记的有限宽度近似至趋一系数。面片质量二次收敛、$k,b_F$ 的确定上盖与连续模，允许先用有限分割作换元再传极限。故最后一式为 $\langle R_d(f),D u_F\rangle$。上述预测是 $D$ 的型核，即在 $\operatorname{Dom}D$ 的图范数稠密，故 (1) 的散度式成立。梯度极分解给投影式。

当 $d$ 远大于支撑半径和支撑到原点的距离，在 (5) 将 $L_X$ 换为 $\ell_X(|x-z|)j_X^\circ(|y-x|)$，误差至多 $C_f d^{-\eta}$，用远端稿 (1) 及 $\ell_X$ 的局部可积性。把 $q_{d,z}(y)$ 换为 $q_{d,x}(y)$ 另付 $O_f(d^{-1})$。故
$$
   \|R_d(f)\|^2
      = 2\pi\ell_X(f,f)
              \int_0^\infty \chi(r/d)^2 r^6 j_X^\circ(r)\frac{dr}{r}
                    +O_f(d^{-\eta'})
$$
某个 $\eta'>0$。这给 (2) 中未投影的大尺度行。对 (4)，把 (5) 的两个权各换成相应环带之和。固定大距离以内的费用由小环范数可和给出。对 $r=|x-y|$ 充分大，环带之和是 $r^2$ 乘一个截断，$r\le L$ 时截断为一，$r>4L$ 时为零。把 $z$ 端权移到 $x$ 只付 $O_{f,h}(r^{-1})$ 的相对尺度误差，即绝对误差至多 $C_{f,h}r$。远端稿的另一相对误差为 $O_{f,h}(r^{-\eta})$，两误差对 $dr/r$ 可积。截断过渡只占固定比的一档，因此得 (4)。

## 投影后远环变小

用 $\mathbf p$ 表水平动量，谱锥给 $A\ge|\mathbf p|$，二者强对易。对 $d\ge1$ 证明
$$
              \|A^{-1/2}V_d(f)\|^2\le C_f d\,g(d)^2 .              \tag{6}
$$
取光滑紧支概率窗 $\rho_0$，令 $\rho_l(x)=l^{-2}\rho_0(x/l)$。当 $|\mathbf p|\le c/l$ 时 $\widehat\rho_l$ 的模至少一半，$c$ 固定。故该低频段的 $V_d(f)$ 二次范数至多 $2\|V_d(f*\rho_l)\|_2$，由平移协变。对 $l\ge1$，单环两条上盖分别给
$$
  \|V_d(f*\rho_l)\|_2\le C_f g(d)
    \begin{cases}
      (d/l)^{\rho/2},&1\le l\le d,\\
      d/l,&l\ge d .
    \end{cases}
$$
第一段在 $d$ 大于支撑半径时用大环界，窗上确界 $O_f(l^{-2})$。$d,l$ 可比时可用另一条界。高于 $c$ 的频率直接用 $C_f g(d) d^{\rho/2}$。对低频按 $l=1,2,4,\ldots$ 求和，每档平方上盖另乘 $C l$。因 $\rho<1$，两段都由 $l\asymp d$ 主导。零动量无原子，因向量中心化且平移混合，故得 (6)。

对非负 $f$ 的大尺度下盖用一枚高度 $d$ 的磁点 $F=X(0,d)$ 作预测，以小壳代表使用。按 $d$ 换单位，由能量尺度及正时间二点导数，
$$
               \|D u_F\|\asymp d^{-1/2} g(d).
$$
在 $|y|\asymp d$ 取尺度 $d$ 参考，$b_F(y)$ 一致可比于 $g(d)$，由固定几何的清洁 Harnack。对 $x$ 在支撑内，$|x-y|\asymp d$ 时
$$
       E[k_d(x,y)Q_d(dx) M_d(dy)]\asymp
                   d^{-4}g(d)\,d^2x\,d^2y.                        \tag{7}
$$
其中 $Q_d,M_d$ 均按远端稿的移动参考。确实 $k_d$ 在该档有统一正常数上下界，$Q_d,M_d$ 相隔固定比例，剥离两端振幅后使用两者均值 $a_d\asymp g(d)/d$、$e_d\asymp d^{-3}$。据此计算，$\langle R_d(f),D u_F\rangle\gtrsim_f g(d)^2$，因一枚 $q$ 和 $y$ 面积共给 $d^4$。除以上述梯度范数即得下盖。

小尺度时，取同一 $f$ 的高度 $\epsilon d$ 预测。由单环 (3) 得
$$
       \langle V_d(f),\xi(f)\rangle
              =\tfrac12\iint f(x)f(y)q_{d,x}(y)K_0(|y-x|)\,d^2x d^2y
                                \asymp_f d^2g(d)^2 .
$$
$K_0(r)=-(g(r)^2)'/r\asymp g(r)^2/r^2$，见[反号核](../../20261211-conformal-locality/choice/magnetic/pressure.md)及磁质量谱。$f$ 在一个固定小圆盘有严格正下盖。按[总能量公式](../../20261211-ising-c4-07-radial-comparison/shell/bridge.md)的水平行和，
$$
          \|D P_s\xi(f)\|\le C\sqrt s\,g(s)\|f\|_{L^2(d^2x)},
 \qquad
          \|\xi(f)-P_s\xi(f)\|\le C s\,g(s)\|f\|_{L^2(d^2x)} .
$$
后一式也可由 $\|(1-P_s)\xi(f)\|^2\le\langle\xi(f),(1-P_s)\xi(f)\rangle$ 及前式沿高度积分。故单环第一条估计给替换 $\xi(f)$ 的费用至多 $C_f\epsilon^{1-\beta}d^2g(d)^2$。固定足够小的 $\epsilon$ 后除以梯度范数，得到 $\|\Pi R_d(f)\|\gtrsim_f d^{3/2}g(d)$，同时给出原向量的小尺度下盖。证完 (2)。

## 两个势

(1)–(2) 与 $D^*$ 闭性给 (3) 首式，并给 (4) 的补空间版本。对 $G(f)$ 的积分，低高度用刚才的梯度估计，高度 $t\ge1$ 时用 $\|D P_t\xi(f)\|\le C_f t^{-1/2}g(t)$，由支撑固定及高度 $2t$ 的二点导数即可。因 $\alpha>1/2$，两端可积。取 $\epsilon<t<L$ 的积分后作用 $D^*$ 得 $P_\epsilon\xi(f)-P_L\xi(f)$，送极限即得 (3) 次式。

最后若 $\mathcal G V(f)$ 属于 $G(h)$ 的闭线性张成，等价于 $A^{-1/2}V(f)$ 属于 $A^{-1/2}\xi(h)$ 的闭线性张成。先取一列逼近的磁窗 $h_j$。在任一水平动量紧环带及 $A$ 有界的谱段上，用 $A^{1/2}$ 得到 $\xi(h_j)$ 在该联合谱段逼近 $V(f)$。还须确保可在**不截法向能量**时作磁线性逼近。固定水平动量紧环带 $D$，用[磁质量表示](loss.md)中的 $a=\sqrt{m^2+|p|^2}$ 与 $\nu$。在该带 $\int a^{-1}d\nu_p$ 与 $\int d\nu_p$ 的比有严格正下界，因它们都是有限连续正函数，$\nu_p(dm)=d\rho(m)/(2a)$。所以截在 $D$ 后 $\xi(h_j)$ 本身是二次 Cauchy，极限由各有限法向段的逼近确定为 $\mathbf1_D(\mathbf p)V(f)$。这些截断仍在 $\mathcal M$ 内。穷尽水平动量，零频无原子，得 $V(f)\in\mathcal M$，由非线性谱判据得尺度律。
