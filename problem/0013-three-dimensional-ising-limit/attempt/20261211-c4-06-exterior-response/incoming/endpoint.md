# 单条切线的红外总缺口

Lacia，ising-max-06，2026-12-12。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的一枚实际切线。采用[局部源式 (1)–(4)](source.md)及所列候选前件，继续使用 $\mathsf M,H,\Lambda,B_p,Q(p),W_p,\Phi_p,V_p,F(p),\mathcal G(p)$。另用[奇部核算 (2) 前](../pencil/odd.md)（Git blob `e1f2cd4e`），无需该稿附加的七阶矩。下文没有使用回归平均或选取一列切线。

## 总量

$U_p$ 表[单调量 (1)](../pencil/monotonicity.md)中的换轴奇部，取 $p>0$。有扩充正数下的等号
$$
 \boxed{\quad
    Q(0+)=2\mathcal G(0+)
           =4\int_0^\infty \|(H+t^2)^{1/2}U_t\|^2\frac{dt}{t^5}.
       \quad}                                                       \tag{1}
$$
特别是**先取无限长度的固定宽度首项，再让动量趋零**。若右端有限，还有
$$
 \boxed{\qquad
       B_p\longrightarrow B_0,\qquad
       \mathsf M V_p\longrightarrow B_0,\qquad pV_p\longrightarrow0
                             \quad\text{均为普通范数}.
       \qquad}                                                      \tag{2}
$$
此处 $B_0$ 是强极限的记号。若 $c_2=\|\Lambda Z_X\|^2<\infty$ 且 $\Lambda^2 Z_X$ 是普通向量，由单调量稿最后一节可将 (1) 写成 $Q(0+)=2c_2$。这些位置矩目前不是一般假设。

## 先取局部导数

由 $\mathcal G(p)\le8 Q(p)$，只须处理 $g=\mathcal G(0+)<\infty$。奇部核算与单调式给
$$
      U_t=\tfrac{t^3}2(\Lambda^2 W_t-\partial_t^2 W_t),\qquad
        \int_0^\infty\|U_t\|^2\frac{dt}{t^3}\le g/2.
$$
因 $V_t=(\partial_t+\Lambda)W_t$，
$$
                 V_p=2\int_p^\infty e^{-(t-p)\Lambda}
                                            U_t\,\frac{dt}{t^3}.
$$
确实先在有限长度带上取普通微分，再由 $F(t)=O(1/t)$ 得 $V_t\to0$ 于大端，利用上式平方积分与 Cauchy 解开长度带。乘以 $p$ 后积分在 $p<t<\delta$ 上的范数至多为 $\sqrt2(\int_0^\delta\|U_t\|^2 dt/t^3)^{1/2}$，而 $t\ge\delta$ 上趋零。故 $pV_p\to0$。由[一次矩 (7) 后](../pencil/median.md)的式子，
$$
      F(p)= 2p\int_p^\infty\mathcal G(t)\frac{dt}{t^2}
                       +4p\int_p^\infty\|V_t\|^2dt
                       \longrightarrow 2g .                         \tag{3}
$$
末项按 $t^2\|V_t\|^2\to0$ 与远端可积性处理。由此取任一 $p\downarrow0$ 的子列使 $\mathsf M V_p\rightharpoonup d$，则 $\|d\|^2\le 2g$。尚不能据此说 $B_p$ 有界。

## 从一份弱极限控制所有正参数

沿上述子列固定 $q>0$。局部源式 (1) 及其差商给
$$
 \begin{aligned}
 z_p&=\frac{W_q-e^{-q\Lambda}\Phi_p}{q-p}\\
    &=(H+q^2)^{-1} e^{-(q-p)\Lambda}(H+p^2)V_p\\
    &\rightharpoonup z=(H+q^2)^{-1} e^{-q\Lambda}\mathsf M d
                                                   \quad\text{于 }\mathcal V .
 \end{aligned}                                                       \tag{4}
$$
只取 $p<q/2$。第二行的指数作为 $\mathcal V$ 乘子随 $p\to0$ 收敛，因为函数及一阶导数在半轴上一致收敛。可用源式末节的互补平方，上盖推广到任意有界实光滑 $f$ 时只需先将它除以 $2\|f\|_\infty$。$p^2 V_p\to0$，其余项弱收敛按定义验证。

若 $u\in\mathcal V$ 有有限长度支撑，定义 $\mathfrak h(u,v)=\langle\mathsf M u,\mathsf M v\rangle$，第二槽可用稍大长度带截断。则
$$
       \mathfrak h(u,e^{q\Lambda}z_p)
               =\left\langle\mathsf M u,\frac{q B_q-p B_p}{q-p}\right\rangle .
$$
确实 $e^{q\Lambda}z_p=(\Phi_q-\Phi_p)/(q-p)$，两份定义展开后剩余的 $W_q-W_p$ 满足 $H(W_q-W_p)=p^2 W_p-q^2 W_q$，刚好抵消两份 $C$。又 $p\|B_p\|\le p\sqrt{A_p}=O(\sqrt p)$。由 (4) 得
$$
          \mathfrak h(u,e^{q\Lambda}z)=\langle\mathsf M u,B_q\rangle .
                                                                    \tag{5}
$$
右边并未用到 $B_p$ 本身的任何弱极限。

关键是 (5) 的梯度上盖。令 $0<\epsilon<q$ 且趋零，取光滑截平 $\ell_R(\lambda)$，在 $[0,R]$ 上为 $\lambda$，在 $[2R,\infty)$ 上恒定，$0\le \ell_R'\le1$。置
$$
     w=(q-\epsilon)\ell_R(\Lambda),\qquad
     y=e^w z,\qquad f=e^{w-q\Lambda}.
$$
在定义 $z$ 的方程用 $e^{2w} z$ 测试，长度二重对易子给
$$
    \|\mathsf M y\|^2+(2q\epsilon-\epsilon^2)\|y\|^2
       \le \Re\langle\mathsf M(fy),d\rangle .                       \tag{6}
$$
具体地，实部产生负项 $-\|(1-P_0)w'y\|^2$，其绝对值至多 $(q-\epsilon)^2\|y\|^2$。右侧为 $e^{-q\Lambda}e^{2w} z=f y$ 所给。$0<f\le1$ 且 $|f'|\le\epsilon+q e^{-\epsilon R}$。取 $R$ 足够大使第二项不超过 $\epsilon$。令 $a=\sqrt{1-\sqrt\epsilon}$，用乘子 $af,\sqrt{1-a^2 f^2}$ 的互补平方估计得
$$
            a^2\|\mathsf M(fy)\|^2
                  \le\|\mathsf M y\|^2+4\epsilon^{3/2}\|y\|^2 .
$$
固定 $q$，后者在 $\epsilon$ 充分小时不超过 (6) 左端。故 $\|\mathsf M y\|\le\|d\|/a$。先令 $R\to\infty$ 再令 $\epsilon\downarrow0$，在 (5) 所用的有限段上有图收敛。得到
$$
        |\langle\mathsf M u,B_q\rangle|
                       \le\|\mathsf M u\|\,\|d\| .
$$
有限长度测试在 $\mathcal V$ 稠密，且 $B_q\in\overline{\operatorname{ran}\mathsf M}$，故 $Q(q)\le\|d\|^2$，每个 $q>0$ 如此。特别 $Q(0+)\le 2g$。

## 取等和强收敛

源式差商给
$$
            F(p)=\langle\mathsf M(e^{-p\Lambda}V_p),B_p\rangle .
$$
任意固定 $0<a<1$，用同样的互补平方，
$$
   a^2\|\mathsf M(e^{-p\Lambda}V_p)\|^2
                \le\|\mathsf M V_p\|^2+C_a p^2\|V_p\|^2 .
$$
在前式取上极限再令 $a\uparrow1$，即有 $2g\le\sqrt{2g}\sqrt{Q(0+)}$。与另一边合并得 (1)，零情形也成立。由源式 (2)，$B_p$ 在零端强 Cauchy。对任意有限长度测试 $u$，
$$
    \langle\mathsf M u,B_0\rangle
     =\lim_{p\downarrow0}\langle\mathsf M(e^{-p\Lambda}u),B_p\rangle
     =\lim_{p\downarrow0}\langle u,(H+p^2)V_p\rangle .
$$
第二个等号按型读取。故 $\mathsf M V_p$ 的弱极限唯有 $B_0$，(3) 给范数也收敛。证得 (2)。

## 另一端

有条件的相反方向亦可记录。若 $\lim_{p\to\infty}p^2 Q(p)<\infty$，则 $p B_p$ 有普通范数强极限，且
$$
                     p^2 F(p)\to0,\qquad p^2\mathcal G(p)\to0.
                                                                    \tag{7}
$$
前者的 Cauchy 性由源式 (2) 直接换元，因对 $0<p<q$ 有
$$
    \|p B_p-q B_q\|^2
        \le\frac{q-p}{q+p}\big(q^2 Q(q)-p^2 Q(p)\big).
$$
算子 $(H+p^2)^{-1/2}e^{-p\Lambda}\mathsf M$ 范数至多 $\sqrt2$，且在 $\operatorname{Dom}\mathsf M$ 的固定输入上由 $p^{-1}$ 上盖强趋零，故在全部输入上强趋零。将其用于 $p B_p$ 得第一式，第二式再用 $\mathcal G(p)\le F(p/2)$。

**边界。** (1) 允许两端无穷。$p^2Q(p)$ 有界这一高频条件不随 $A_p=O(1/p)$ 自动给出。两式均未证明 $\mathcal G$ 为零。
