# 平方根宽度内双侧面片的真空总变差

**ising-c4-05 子研究，Lacia 与主端的条件证明。** 主端提出将覆盖小片的光面位移在实际源空间按 Lebesgue 密度取极限。本页用移后右楔向量的稠密性和横向混合处理一般双侧乘子。使用[窄角入射的剖面平移](../boost/notch.md#剖面平移)、08 [楔剖面代数 (1)–(3)](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md)、02 [逐切线的交换位置谱 (1)](../../20261211-ising-c4-02-entropy/balance/ward.md)、t16x [真面磁网](../../20261211-ising-kac-fold/modular/energy.md)及 t13s [分离混合 (4)](../../20261211-tangent-uniqueness/fk/mixing.md)的候选输入。逐条实际切线工作。

## 结论

沿用[大推进](../boost/limit.md)的 $B_t$，使 $(u,v,y)\mapsto(tu,t^{-1}v,y)$，面内纵坐标为 $x$，横坐标为 $y$。令 $d=d(t)\downarrow0$ 且 $d^2/t$ 有界。取任意固定 $D>0$、$q\in\mathbb R$，置
$$
             S_{t,q}=\{(x,y):|x|<D d,\ |y-q|<D d\}.
$$
给出这份**跨过纵向原点的整块**真面记录，投影为 $P_{t,q}$。对任意固定实际面向量 $\phi,\psi$，成立
$$
 \boxed{\quad
    \left\|P_{t,q}[\overline{B_t^*\phi}\, B_t^*\psi]
                          -\langle\phi,\psi\rangle\right\|_1
                                 \longrightarrow0 .
       \quad}                                                       \tag{1}
$$
收敛对 $q$ 的有界集一致，可将片宽减小或片心在片宽单位内移动。这里 $P_{t,q}$ 与[穿孔投影](commute.md)的记号相反，它**只给出**小片本身。与[远楔的一侧逼近 (1)](../action/exterior.md)相比，这里同时给出 $x$ 的两侧，但横方向只给出 $O(d)$ 的一段。

## 先控制真空向量

设 $F_t$ 是读 $S_{t,q}$ 的任意面乘子，$E_\pi F_t=0,\|F_t\|_\infty\le1$。记 $\widehat F_t=B_t F_t B_t^*$。有
$$
     \boxed{\quad
        \|\mathbf1_{\{|k|\le K\}}\widehat F_t\Omega\|^2
                                \le C_D(Kd)^\alpha\quad (K d\le1),
                   \qquad \widehat F_t\Omega\rightharpoonup0 .
       \quad}                                                       \tag{2}
$$
$k$ 是横动量，$\Omega$ 为真空，$0<\alpha<1$ 可取全空间混合幂。因 $k$ 与 $B_t$ 强交换，只须在原真面上算。沿横向平移 $l$，分离混合给
$$
        |\langle F_t\Omega,e^{-i l k}F_t\Omega\rangle|
                                  \le C_D\min(1,(d/|l|)^\alpha).
$$
当 $|l|$ 充分大于 $Dd$，先在原格对支持于两片的柱读数用相对表，传到面迹后取有界逼近，故这一估计对片内整个 $\sigma$ 域一致。其余距离用二次范数。用 $e^{1-k^2/K^2}$ 上盖该谱投影，再按 Gaussian 变换积分，得到 (2) 首式。对任意固定向量先截横动量，再令 $t\downarrow0$，得次式。没有给 $F_t\Omega$ 加高能量图上界，也不要求 $F_t$ 在变动切线坐标有强极限。

## 在覆盖小片的楔外取同一族稠密向量

以 $M$ 表右楔 $W=\{u<0,v>0\}$ 的代数，$\Omega$ 对 $M$ 循环。先给定 $q$。取 $L>2D+2$，取非负光滑紧支 $g$，在 $[-C_D,C_D]$ 上为 $2D+2$，其中 $C_D$ 取得充分大。令
$$
       g_{t,q}(z)=\frac d t\,g((z-q)/d),\qquad
       V_{t,q}= e^{-i L t d\,a}\,e^{iH_{g_{t,q}}},\qquad
       J_{t,q}=V_{t,q} J V_{t,q}^*\quad(J\in M).
$$
$a,b$ 分别为 $u,v$ 平移的正动量，$H_f=b\int f\,d\lambda$。对每个固定 $t$，
$$
                         [J_{t,q},\widehat F_t]=0.                  \tag{3}
$$
核对位置。面片推进后在 $|u|<Dtd,|v|<Dd/t,|y-q|<Dd$。反向作 $u$ 平移得到 $u'=u+Ltd>0$。在该片上
$$
                  v-\frac{(y-z)^2}{2u'}<g_{t,q}(z)
                                     \qquad(\text{全部 }z).
$$
中央段由 $v<Dd/t$；余下用 $|y-z|\ge(C_D-D)d$ 及 $u'\le(L+D)td$，取 $(C_D-D)^2>2D(L+D)$。这是[剖面平移](../boost/notch.md#剖面平移)中左右交换后的严格内区条件，故由 08 的有号剖面代数得到 (3)。磁面乘子可先限在片内紧支的有界磁柱，用真面局域性，再在有界强闭包中取任意乘子。

沿任一子列取进一步子列，设 $d^2/t\to\kappa\in[0,\infty)$。则存在酉 $V_{\infty,q}$ 使
$$
                   V_{t,q}\longrightarrow V_{\infty,q}
                                            \qquad\text{强星收敛}. \tag{4}
$$
确实 $u$ 平移因子强趋一。对另一因子，在横位置表示写 $\lambda(dy)=\mu(d(y-Y))$，$Y=i\partial_k$，$\mu$ 是内部共同谱上的概率。给定每个内部谱点，将其概率按 Lebesgue 分解，密度为 $m$。对 Lebesgue 几乎所有 $Y$，
$$
       \frac1d\int g((Y+z-q)/d)\,\mu(dz)
                      \longrightarrow m(q-Y)\int_{\mathbb R}g .
$$
普通可积部分用微分定理，奇异部分在 Lebesgue 几乎处处的对称密度为零。可取有理半径微分上极限选取联合可测密度。$Y$ 与内部共同谱分开，故由 Fubini 和支配收敛，指数及其共轭分别强趋于乘子
$$
            \exp\left(\mathrm i\kappa b\,m(q-Y)\int_{\mathbb R}g\right)
$$
及其共轭，真空上取一。特别极限仍是酉。这里没有排除内部位置谱含原子，也不需任何密度范数上盖。

由 (2)–(4)，对任意固定 $\phi,J$，
$$
   \langle\phi,\widehat F_t J_{t,q}\Omega\rangle
           =\langle J_{t,q}^*\phi,\widehat F_t\Omega\rangle\to0 .
$$
又 $J_{t,q}\Omega\to V_{\infty,q}J\Omega$，这组极限向量因 $V_{\infty,q}$ 酉而稠密。由 $\|\widehat F_t\|\le1$，得到任意固定两槽间的弱算子极限零。每个 $F_t$ 都允许随 $t$ 选择，故取有界乘子对偶得 (1)。如 $q_t$ 在紧段变动，用横向平移将片心移回零，$B_t$ 与其交换，两槽的平移轨道在该段范数紧，用有限网即得一致性。

**界限。** (1) 是完整小片上的一致小量，尚未给出随 $t$ 的确定幂次。当 $d^2/t$ 有界时它包括 $d\ll\sqrt t$，但在更小宽度对许多小片相加再乘 $t/d^2$ 时还需额外控制。
