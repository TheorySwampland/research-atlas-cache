# 一次磁标记的能量迹与任意磁柱的端点

以下为[原任务](INDEX.md)的条件推导。用 07 的[联合闭型 (1)–(5)][form]、[梯度交织 (1)][transfer]、[强入口 (1)][entrance]及本端的[联合入域 (1)](../mirror/domain.md)，再用 03 的[混合分部积分 (1)][ibp]、[局部质量 (1)–(3)][mass]和所引工作稿。只在一条实际归一磁切线上工作。

## 两份测度

以 $\xi$ 表真面迹，$\pi$ 为其律。按 07 的固定参考 $H$ 取
$$
  \mu(d\xi,dy)=\pi(d\xi)M_\xi(dy),\qquad
  q(d\xi,dy)=\pi(d\xi)Q_\xi(dy),\qquad
               M=M_2^H,\quad Q=M_1^H .
$$
这是同一标准 Borel 空间 $E$ 上两份互奇异的测度。联合闭型 $\mathfrak h$ 的基础空间为 $\mathscr H=L^2(\mu)$，域为 $\mathscr V$，算子为 $K$，$S_t=e^{-tK}$。真面半群为 $P_t=e^{-tA}$，闭梯度 $D$ 满足 $D^*D=A$。写 $\delta=D^*$ 在 $\mathscr V$ 上的限制。下文 $\|\cdot\|_2$ 标明测度，未标明时为 $\pi$ 的二次范数。

**结论。** 有唯一从 07 的测试代数延拓的迹
$$
   \mathcal T:\mathscr V\longrightarrow L^1_{\mathrm{loc}(y)}(q),
    \qquad
   \boxed{\quad \int f(y)|\mathcal T v|\,dq
             \le \|\xi(f)\|_2\,\mathfrak h(v,v)^{1/2} .\quad}       \tag{1}
$$
这里 $f\ge0$ 光滑紧支，右端不加 $\|v\|_{\mathscr H}$。迹保正、保绝对值和有界乘积。若 $v$ 有一致有界、逐记录关于 $y$ 连续的版本，则 $\mathcal T v$ 就取此版本。

以 $a q$ 记 $v\mapsto\int a\mathcal T v\,dq$，只要求 $a$ 有界 Borel 且在位置上紧支。它属于齐次能量对偶，记为 $\mathscr V_{-1}$，即以 $\mathfrak h^{1/2}$ 为半范数的连续泛函空间。实际计算可用
$$
            a q= K^{1/2} h_a,\qquad h_a\in(\ker K)^\perp,
         \qquad \|a q\|_{-1}=\|h_a\|_{\mathscr H},
$$
等式指配对 $\langle h_a,K^{1/2}v\rangle_{\mathscr H}$。对
$$
 F=\psi(\xi(f_1),\ldots,\xi(f_n)),\qquad
      \partial_y F=\sum_j\psi_j(\xi(f_1),\ldots,\xi(f_n)) f_j(y)
$$
取实光滑紧支 $f_j$，$\psi_j$ 是偏导，先令 $\psi$ 的一阶导数有界。则
$$
 \boxed{\begin{aligned}
    \langle q\,\partial F,v\rangle&= E_\pi[F\,\delta v] ,
                    && v\in\mathscr V,\\
    S_t(q\,\partial F)&=D P_t F,
                    && t>0,\\
    \|q\,\partial F\|_{-1}^2&=\operatorname{Var}_\pi F .
 \end{aligned}}                                                     \tag{2}
$$
这里 $S_t(aq)=K^{1/2}S_t h_a\in\mathscr V$，$t>0$。特别对两个这样的面磁柱
$$
 \boxed{\quad
   \langle q\,\partial F,S_t(q\,\partial G)\rangle
     =-\frac d{dt} E_\pi[F P_t G],\qquad
   \int_0^\infty\langle q\,\partial F,S_t(q\,\partial G)\rangle\,dt
     =\operatorname{Cov}_\pi(F,G) .
 \quad}                                                            \tag{3}
$$
所有多项式 $\psi$ 也可使用 (2)–(3)。任意两端 $a q,b q$ 代替两个梯度时左端的积分仍绝对收敛，并满足
$$
 \boxed{\quad
   \int_0^\infty|\langle a q,S_t(b q)\rangle|\,dt
       \le \|a q\|_{-1}\|b q\|_{-1}
       \le \|\xi(f)\|_2\|\xi(g)\|_2,\quad
             |a|\le f(y),\quad |b|\le g(y).
 \quad}                                                            \tag{4}
$$
不要求 $a,b$ 有任何导数。特别是上述多项式扩张时，最后一个界可只在有界截断上使用。

## 取绝对值的估计

对 $v$ 为有限和 $p(y)J(\xi)$，$p$ 光滑紧支，$J$ 为正高度有界预测的光滑函数，先取多项式 $J$。由[混合分部 (1)][ibp]，将其中磁窗 $\xi(f)$ 前的乘子 $J$ 移至散度内，有
$$
 E_\pi[\xi(f)\,\delta v]=\int f v\,dq,
 \qquad
    \delta(p J)=J L_p u_H-\int p(z)D_zJ\,M(dz).
$$
这里 03 稿采用动参考，换为固定参考只吸收相对梯度的一个或两个因子，见[强入口稿的两种标记][entrance]。在预测的有界值域上用一阶一致多项式逼近，$\delta v$ 的两项均二次收敛，因为 $M$ 在紧片有二次矩且正高度梯度有确定上盖。由 07 的平方和式 $\|\delta v\|_2\le\mathfrak h(v,v)^{1/2}$。对 $f\ge0$，在上式以 $|v|$ 代 $v$ 即得 (1)。这里说明此步的代数合法性。

先取 $\phi_\epsilon(s)=\sqrt{s^2+\epsilon^2}-\epsilon$。$\phi_\epsilon(v)$ 可在固定位置支撑内用 $v$ 的无常数项多项式一阶一致逼近。因为联合型中记录导数 满足 普通链式法则，且位置跳项用割线系数即可，逼近在型范数下成立，亦在 $L^1(q)$ 收敛。未加势的型不增，势有界，其贡献在 $\epsilon\downarrow0$ 时趋于原势贡献。因此对测试代数已有 (1)。该估计给出所要的连续延拓，位置局部可用光滑上盖窗穷尽。

迹与取绝对值交换，可用代数逼近 $v_j\to v$，再取 $\phi_{1/j}(v_j)$。后者在型域有界且在 $\mathscr H$ 强趋 $|v|$，因而任何型弱聚点都是 $|v|$。迹在局部 $L^1(q)$ 强趋 $|\mathcal T v|$，由弱极限的唯一性即得交换。常数一按[尾积分][tail]逼近，迹也是一。取有界乘积时，先用定界的光滑截断逼近有界 $v,w$，对它们的积用相同弱极限法。截断可选在原值域上为恒等、斜率有上盖且在零处为零。对固定测试代数元素用多项式逼近即可保持每一步的迹相合。

## 对偶中的梯度

在 $D=U A^{1/2}$ 的极分解下，$U$ 是从 $L^2_0(\pi)$ 到 $\overline{\operatorname{Ran}D}$ 的等距映射，因 $\ker A=\mathbb R1$，见 07 [严格性][entropy]末段。由交织，$S_t U=U P_t$ 且 $\overline{\operatorname{Ran}D}$ 是约化子空间。对每个 $v\in\mathscr V$，
$$
         U^* K^{1/2}v=A^{1/2}U^*v=D^*v .
$$
所以 $F\mapsto(v\mapsto E[F\delta v])$ 在齐次对偶中的代表为 $U(F-EF)$。在测试代数上再应用 03 的混合分部，得到代表的泛函恰为 $q\,\partial F$。对于非多项式，可用如下不涉及加权多项式稠密性的方式验证。令 $F_s=\psi(P_s\xi(f_1),\ldots,P_s\xi(f_n))$。则 $F_s\to F$ 于 $L^2(\pi)$。普通链式法则给出
$$
     E[F_s\delta v]
       =E\int v\sum_j \psi_j(P_s\xi(f_1),\ldots)\, B_s[f_j]\,dM,
                     \qquad B_s[f]=D P_s\xi(f).
$$
固定正 $s$，预测可用有界壳代表，链式成立。送 $s\downarrow0$，按 07 [强入口 (1)][entrance]对每个有限和的项在位置上积分后为 $L^2(\pi)$ 强收敛。乘子在 $\pi$ 下有界且依概率收敛，右端趋于 $\int v\,\partial F\,dq$。由 (1) 和型稠密性延到整个 $\mathscr V$。多项式则先用 03 的公式，再将 $\psi$ 在越来越大的坐标球外光滑截断。函数值在 $L^2(\pi)$ 收敛，偏导在局部 $L^1(q)$ 收敛，由 Wick 及 $Q$ 局部二次矩足够。对应泛函在齐次对偶收敛并给测试代数上的相同表示。对整个 $\mathscr V$ 的绝对积分也成立，见下段。

由极分解即得 (2)，(3) 用正时间谱微分及平移混合。对任意两个齐次对偶元，配对等于 $\langle K^{1/2}S_{t/2}h_a,K^{1/2}S_{t/2}h_b\rangle$，故按时间 Cauchy 得 (4)。对多项式增长的 $\partial F$，可按各 $\xi(f_i)$ 的绝对值幂逐项上盖。要让每项都由一个非负磁梯度支配，先改用有限个非负光滑紧支窗 $g_i$ 线性生成全部 $f_j$，再取 $\ell$ 为非负整数，使各增长幂不超过 $2\ell$。对 $g_j(y)(1+|\xi(g_i)|^{2\ell})$ 用 $g=g_i+g_j$ 和 $g'=2g_i+g_j$，有
$$
   g_j(y)(1+|\xi(g_i)|^{2\ell})
      \le C_\ell\left[g(y)(1+|\xi(g)|^{2\ell})
                      +g'(y)(1+|\xi(g')|^{2\ell})\right].
$$
右端为磁多项式的非负梯度。对非负多项式梯度，前述代数配对及取绝对值的证明给与 (1) 同型的估计，右端的 $\|\xi(f)\|_2$ 换成该多项式的标准差。故任意有多项式增长的偏导与 $\mathcal T v$ 的乘积可积，且按型逼近与代数公式相合。

## 连续位置版本

对于逐记录连续的一致有界版本 $v$，有 $\int f(y)\mathcal T v\,dq=\lim_{s\downarrow0}\langle B_s[f],v\rangle_{\mathscr H}$，因为 $S_s(fq)\to fq$ 在齐次对偶中强成立。右端可用 07 [强入口 (1)][entrance]以有限位置网格换成 $\int fv\,dq$。具体先取 $f\ge0$，在固定紧片内用网格上的随机有界系数逼近 $v$，模误差按 Cauchy 与 $\int_{\rm 片} B_s[f]dM$ 的一致二次上盖处理，再穷尽位置。为免估计无穷尾，可把 $v$ 先乘任一确定光滑紧支位置截断，乘积仍在 $\mathscr V$ 且迹乘同一截断。上式还可把 $v$ 乘任意有界预测代数系数，故在每个紧片上有 $\mathcal T v=v$，因为这些预测生成 $\pi$ 资料而 $q$ 的局部记录边际对 $\pi$ 绝对连续。这一结论特别适用于各 $B_s[f]$，$s>0$。没有在 $s=0$ 把 $\mu$ 与 $q$ 的零集作相同解释。

[form]: ../../20261211-ising-c4-07-radial-comparison/shell/form.md
[transfer]: ../../20261211-ising-c4-07-radial-comparison/shell/transfer.md
[entrance]: ../../20261211-ising-c4-07-radial-comparison/shell/entrance.md
[tail]: ../../20261211-ising-c4-07-radial-comparison/shell/tail.md
[entropy]: ../../20261211-ising-c4-07-radial-comparison/shell/entropy.md
[ibp]: ../../20261211-ising-c4-03-even-channel/boundary.md
[mass]: ../../20261211-ising-c4-03-even-channel/mass.md
