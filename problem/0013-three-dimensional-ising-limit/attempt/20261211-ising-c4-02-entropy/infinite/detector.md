# 实时间应力的直线探测器

ising-02，Lacia。固定[原模型](README.md#使用范围)的任一实际磁切线。用 t16w 的[单块更新 (1)–(2)][score]和[有界探测器 (3)、(5)][detector]，另用 08 的[实时间应力 (1) 及从属关系][stress]。下文为在这些候选输入下的推论，不需要伸缩律。允许输入和输出能量窗分别变大，常数只有多项式增长。上游若有一致常数，结论也在各切线上一致。

## 模卷积

取右楔内固定紧菱形中的实张量窗 $f\in C_c^\infty$，记 $A=\overline{T(f)}$。$D$ 为物理能量，$E_H=\mathbf1_{D\le H}$。记 $A_s=e^{isB}Ae^{-isB}$，$B=-\log\Delta/(2\pi)$，$J$ 为楔模共轭。取 $2/3<\lambda<1$，
$$
 \begin{gathered}
      h(z)=\exp[-\cosh(\lambda(z-i\pi/2))],\qquad k(s)=h(s+i\pi),\\
      C=\int h(s)A_s\,ds,\qquad C'=\int k(s)J A_s^*J\,ds,\qquad
      L=C'-C .
 \end{gathered}
$$
积分先在 $\mathcal D_\infty=\bigcap_m\operatorname{Dom}(1+D)^m$ 上定义，伴随配对同样如此。用 $L(x)$ 表沿零时面中任一固定单位方向 $e$ 平移 $x$ 后的算子。有 $L\Omega=0$，且存在常数 $C_0,p<\infty$ 使
$$
\boxed{\begin{aligned}
   \left(\int_{\mathbb R}\|E_{H'}L(x)E_H w\|^2dx\right)^{1/2}
        &\le C_0 (1+H+H')^p\|w\| ,\\
   \|E_{H'}Lw\| &\le C_0 (1+H+H')^p\sqrt\delta\,\|w\| .
\end{aligned}}                                                       \tag{1}
$$
第二行要求 $w=E_Hw$ 的 $e$ 方向动量支在长度 $\delta$ 的任意区间。允许把 $h$ 乘以在闭条带上有界、在内带全纯并连续至边界的函数，同时相应改变 $k$。常数只多付该乘子的上盖。固定菱形和 $\lambda$ 时，$C_0$ 只需 $f$ 的有限个光滑半范数，在这些半范数的单位球上一致。

## 共同的算子截断

置 $P_M^A=\mathbf1_{[0,M]}(|A|)$，$A^{[M]}=A P_M^A$。它在同一局部代数内且范数至多 $M$。令 $P_M^A$ 只在形成 $A^{[M]}$ 时使用，随后照原式推进、反射、积分。对 $v\in\mathcal D_\infty$，由 $A^*v=Av\in\mathcal D_\infty$，
$$
 \begin{aligned}
   \|(A-A^{[M]})v\|&\le M^{-1}\|A^*Av\|,\\
   \|(A^*-(A^{[M]})^*)v\|&\le M^{-1}\|AA^*v\| .
 \end{aligned}
$$
首式用 $|A|$ 的谱积分，次式用 $(A^{[M]})^*v=P_M^A A^*v$。由[能量图 (1)][stress]，右端均至多 $C M^{-1}\|(1+D)^6v\|$。实推进只把能量上限乘至多 $e^{|s|}$，反射 $J$ 保持能量。绝对值 $|h(s)|+|k(s)|\le C\exp(-c e^{\lambda|s|})$，故上述积分及伴随在 $\mathcal D_\infty$ 上存在，且截断积分及伴随在每个 $E_H$ 上按算子范数收敛。由[有界模卷积 (5)][detector]，每一个 $M$ 都有 $L^{[M]}\Omega=0$，故 $L\Omega=0$。这里不要求 $A$ 本质自伴。

将 $L$ 在 $j\le|s|<j+1$ 的一块记为 $A_j$，$S_j=\sum_{l=0}^j A_l$。按同一规则写 $A_j^{[M]}, S_j^{[M]}$。在伴随所在一侧得到
$$
 \begin{aligned}
   \|A_j^*E_{H'}\|&\le C (1+H')^3 e^{-c e^{\lambda j}},\\
   \|(S_j^*-(S_j^{[M]})^*)E_{H'}\|&\le C M^{-1}(1+H')^6,\\
   \|A_j^{[M]}\|&\le C M e^{-c e^{\lambda j}} .
 \end{aligned}                                                       \tag{2}
$$
所有 $c>0$ 可减小。共轭后的图上盖来自同一推进积分。式中 $A_j^*,S_j^*$ 指实际伴随限制到所用能带，定义在此带上可直接由上述积分的配对核实。

## 只估给定外部后的部分和

令 $B_j$ 是固定中心、半宽 $r_j=R e^j$ 的零时方片，$R\ge1$ 充分大。由[有界探测器的局域几何][detector]，$A_l^{[M]}$ 在 $l\le j$ 时与 $B_j$ 外所有有界磁乘法对易。记 $P_j$ 为给定该片外全记录的条件期望，$Q_j=1-P_j$。则 $P_{j+1}\le P_j$。对 $\eta=E_{H'}\eta$，令 $a_l^{[M]}=A_l^{[M]}\Omega$。在 $\mathcal H=L^2(\pi)$ 有
$$
   P_j (S_j^{[M]})^*\eta
      =P_j\left(\eta\,\overline{\sum_{l\le j}a_l^{[M]}}\right)
      =-P_j\left(\eta\,\overline{\sum_{l>j}a_l^{[M]}}\right).          \tag{3}
$$
第一式只须测试有界片外向量。第二式用的是同一 $M$ 下**整条**模卷积消去真空。乘积及求和在二次空间成立，具体地，对每一项在[有界探测器 (3)][detector]的证明中选虚时 $t=r_l^{2/3}(1+H')^{-1/3}$，得到
$$
       \|\eta\,a_l^{[M]}\|
          \le \exp\big(C(r_l(1+H'))^{2/3}\big)
                       \|A_l^{[M]}\|\,\|\eta\| .                    \tag{4}
$$
也适用于 $\eta\,\overline{a_l^{[M]}}$。因此收敛绝对，其和由几乎处处收敛子列识别。

令 $d=2/(3\lambda-2)$。当 $r_j\ge C_1(1+H')^d$ 且 $C_1$ 充分大，(4) 的正指数在所有 $l>j$ 均不超过 $(c/2)e^{\lambda l}$，其中 $c$ 取 (2) 第三行的指数。此时用 (2)–(4) 得
$$
        \|P_j S_j^*E_{H'}\|
            \le C M^{-1}(1+H')^6 + C M e^{-c_1 e^{\lambda j}} .
$$
在**这个**估计中取 $M=\exp(c_1 e^{\lambda j}/2)$。对较小的 $r_j$ 直接用 (2) 首行求和。于是有
$$
 \boxed{\quad
    \|P_j S_j^*E_{H'}\|\le
      \begin{cases}
         C(1+H')^3,&r_j<C_1(1+H')^d,\\
         C(1+H')^6 e^{-c_2 e^{\lambda j}},&r_j\ge C_1(1+H')^d .
      \end{cases}
      \quad}                                                       \tag{5}
$$
这里的 $M$ 可逐 $j$ 变，因左边已是未截断的部分和。未用 $\eta(A\Omega)$ 的二次范数估计。

## 分部求和

对任意 $\eta=E_{H'}\eta$，
$$
          L^*\eta
           =\sum_{j\ge0} Q_j A_j^*\eta
              +\sum_{j\ge0}(P_j-P_{j+1})S_j^*\eta .                 \tag{6}
$$
先算至 $J$，第一和取至 $J$，第二和取至 $J-1$，余项是 $P_J S_J^*\eta$。由 (5) 该项趋零。两和由 (2)、(5) 绝对收敛，因 $P_j-P_{j+1}$ 是 $P_j$ 的子投影。同时它也是 $Q_{j+1}$ 的子投影。故
$$
 \|E_{H'}Lw\|
       \le\sum_j\|A_j^* E_{H'}\|\,\|Q_jw\|
               +\sum_j\|P_jS_j^*E_{H'}\|\,\|Q_{j+1}w\| .
$$
在每个平移处只需同步平移方片。用[单块更新的直线平方和及窄动量式][score]，每一项取直线二次范数多付 $C\sqrt{r_{j+1}}(1+r_{j+1}H)^{m/2}$，对窄动量则再乘 $\sqrt\delta$ 作定点上盖。由 (2)、(5) 两和均至多增长为 $1+H+H'$ 的固定幂。这给 (1)。

**可用范围。** 此证明按模卷积的整条真空恒等式运作。对实时间应力的一枚紧局域窗并未直接得到 (4) 的无界版。将 (1) 用于[压缩的剪切波](compression.md)还要构造与所需真空波相合的局域左右代表，并处理带外图范数。两步不由 (1) 自动给出。

[score]: ../../20261211-conformal-locality/horizon/score.md
[detector]: ../../20261211-conformal-locality/horizon/detector.md
[stress]: ../../20261211-ising-c4-08-even-spectrum/operator.md
