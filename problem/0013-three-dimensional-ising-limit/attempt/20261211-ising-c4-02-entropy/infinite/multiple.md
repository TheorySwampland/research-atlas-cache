# 多次位置读数后的换轴正交式

Lacia，ising-02。模型及上游同[一次位置导数 (1)–(5)](derivative.md)和[任意次连续性 (1)–(3)](strong.md)。取[回归平衡 (1)、(7)](../balance/return.md)的伸缩不变测度 $m$，仅需 $\int\sqrt b\,dm<\infty$。总质量允许无穷。以下仍为候选。

## 记号及结论

令 $P$ 为有限个 $G_g=\mu_X(g)$ 的乘积的有限复线性组合。各剖面 $g\in C_b^\infty(\mathbb R)$ 可为复值，每项乘积至少有一枚在零点消失的因子。允许取任意多个 $\nu(y)=I-\mu_X(e^{iyv})$ 的乘积。这里 $\mu_X$ 是同一条切线上的交换正算子值测度，特别在共同谱表示中是对**同一枚**条件位置概率读数。并未将它换成平均位置的乘积。

取任意非零实动量 $p$，用 $D_p=(M^2+p^2)^{1/2}$，置
$$
       L_p=-\frac{p^2}2 J_\ell[(M^2+p^2)^{-1}],\qquad
       U_p=\mathscr R(p)N_p,\qquad
       R_p=U_p-L_p .
$$
其中 $J_\ell$ 为物理迹标签，$R_p$ 只在本页表示这个差。$D_pR_p$ 在全轨道一次和二次范数中均有限。对任意 $p,q\ne0$ 有
$$
 \boxed{\qquad
    \int_S \left[
        p^{-2}\langle D_pR_p,D_p P Z_q\rangle_X
         + q^{-2}\langle D_q P^* Z_p,D_q R_q\rangle_X
                \right]dm=0 .
    \qquad}                                                        \tag{1}
$$
两项各自绝对可积。特别
$$
 \boxed{\quad
    \int_S\langle D_pR_p,D_p P Z_{-p}\rangle_X dm=0 .
      \quad}                                                       \tag{2}
$$
$m$ 有限时，(2) 是真正的 Hilbert 正交。一般 $m$ 下，$D_p P Z_{-p}$ 未必全轨道平方可积，(2) 仅指上述有限配对。若这枚向量确实在二次空间，则仍有普通正交。没有在 (1)–(2) 中允许任意的中心乘子。

还可用不含迹差的等式
$$
    \boxed{\quad
       \int E_p(U_p,\nu(y)Z_{-p})dm=p^2 Q(p,-y)
                         \qquad (y\in\mathbb R).
     \quad}                                                        \tag{3}
$$
这里 $E_p$ 是[一次位置稿](derivative.md)的质量型，$Q$ 是[二动量核](kernel.md)。所以 $y=p$ 时右端为零，$y=-p$ 时为 $|p|^3 Q(1,1)$。

## 逐条微分

将每个剖面减去零点值再展开，故可假定所有因子都在零点消失。先取一项，令
$$
     P=\prod_j G_{g_j},\qquad
     \mathcal D P=\sum_j G_{v g_j'(v)}\prod_{k\ne j}G_{g_k}.
$$
其中 $v$ 为实际横向位置，$\mathcal D$ 只在位置乘子上作用。记 $K_X^P(p,q)=\langle Z_p,P Z_q\rangle_X$。内部双对易子仍给
$$
    4\langle Z_p,(\mathcal D P) Z_q\rangle_X
        = E_p(\kappa Z_p,P Z_q)+E_q(P^* Z_p,\kappa Z_q).
                                                                    \tag{4}
$$
具体地，在[一次位置稿 (3)](derivative.md#双对易子与去截断)中把 $A$ 换为 $P$。对 $[G_R,[M^2,P]]/2$ 按每个因子作 Leibniz 展开，因所有乘子彼此对易。各项只需将 $g$ 换为 $g_j$，其余因子有界。源误差仍由 $|P|\le C\min(1,\Lambda^2)$ 控制，$P Z_q,P^*Z_p$ 在质量一阶图内的近似见[多次连续性稿](strong.md#调和能量)。$R\to\infty$ 后双对易子恰给 (4)。逐谱微分 $\mu_X(g_j(e^s\,\cdot))$ 时，在零点可减去常斜率所给的线性项，故相应读数模至多 $C\Lambda^2$，用 $\Lambda Z_p,\Lambda Z_q$ 即可取导。

由尺度换元，
$$
           \dot K_X^P
             =(1-p\partial_p-q\partial_q)K_X^P
                             -\langle Z_p,(\mathcal D P) Z_q\rangle_X .
$$
因此以 (4) 代入[一次位置稿的两个输入微分](derivative.md#两个输入的微分)，
$$
  \begin{aligned}
     2\dot K_X^P
       ={}& \langle Z,P Z_q\rangle_X+\langle Z_p,P Z\rangle_X\\
          &-p^{-2}E_p(U_p,P Z_q)-q^{-2}E_q(P^*Z_p,U_q).
  \end{aligned}                                                     \tag{5}
$$
右侧各项仍由 $C W(X)$ 上盖。确实有理波及 $P Z_q$ 的逐条图范数一致有界，$U_p$ 图范数为 $O(W)$。另两项由[包络 (4)](weight.md#逐条切线的包络)在两端分带，$P$ 在短端多给 $C\Lambda^2$。由[任意次连续性 (3)](strong.md)，$K_X^P$ 在全部切线上连续，故回归平衡给 $\int\dot K_X^P dm=0$。

## 迹波读出

有
$$
     p^{-2}E_p(L_p,P Z_q)=\langle Z,P Z_q\rangle_X .                \tag{6}
$$
在左侧 $J_\ell$ 的质量函数乘 $\sin(\epsilon M)/(\epsilon M)$ 后，先以通常的内积把质量平方移到第一槽，剩下 $-J_\ell[\sin(\epsilon M)/(\epsilon M)]/2$。在 $\Lambda>\epsilon$ 它正好给 $Z$，见[单条尾 (1)](../balance/zero.md)。在 $\Lambda\le\epsilon$ 第一槽范数至多 $C\epsilon^{-1/2}$，第二槽至多 $C\epsilon^{3/2}$，由 $|P|\le C\Lambda^2$ 及二幂上盖。零长度不贡献。在左边去掉截断用原质量图内的支配收敛，在右边对 $Z$ 仍按二幂求和。得 (6)。

由[混合稿 (1)](../balance/mixed.md)在 $J_\ell$ 上使用 $p^2/(2\sqrt{M^2+p^2})$ 可知 $D_pL_p$ 的中心一次及无穷次范数均有限。$D_pU_p$ 同理，故 $D_pR_p$ 的一次和二次范数均有限。把 (6) 和换槽式用于 (5) 即得 (1)。

## 反号两槽

记 $\mathcal J$ 为楔共轭在内部空间的反酉作用。由 08 [内部测度的对称性](../../20261211-ising-c4-08-even-spectrum/ward/measure.md#一阶二阶矩与对称)，对实剖面有 $\mathcal J G_g\mathcal J=G_g$，故 $\mathcal J P\mathcal J=P^*$。同一反酉保持 $M,\kappa$，保持 $J_t,J_\ell$ 的实输入而反转 $J_w$ 的实输入，见 08 [径向稿的实结构](../../20261211-ising-c4-08-even-spectrum/radial.md)及 07 [单切线反酉](../../20261211-ising-c4-07-radial-comparison/orbit/jump.md#仅用实动量)。因此 $\mathcal J Z_p=Z_{-p}$，$\mathcal J L_p=L_{-p}$，且 $\mathcal J U_p=U_{-p}$，末式可直接用 $U_p=p^2\kappa Z_p/2+W_p$ 及有理波验证。正长度上的稳定式按长度窗先作。故在 $q=-p$ 时，(1) 第二项由反酉恰等于第一项，不需取实部，即得 (2)。最后在 (2) 用 $P=\nu(y)$ 及 (6)，按反酉
$$
            \langle Z,\nu(y) Z_{-p}\rangle_X
                         =\langle Z_p,\nu(y)Z\rangle_X
$$
即得 (3)。$Q(p,-p)=0$ 来自[双动量长度核 (1)](kernel.md)的可去极点。

**范围。** 正交式中的可测位置乘子可以沿已证明的图逼近扩张。单有共同谱上的逐点收敛尚不足以通过质量型。尤其未把真实迹向量的质量函数直接当成上述位置乘子，也未从正交推出 $R_p=0$。
