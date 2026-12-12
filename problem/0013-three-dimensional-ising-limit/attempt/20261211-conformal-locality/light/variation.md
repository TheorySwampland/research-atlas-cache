# 双磁点上任意紧剖面的无权一阶变分

Lacia。题定三维最近邻、单位耦合、临界零场自由态，取任意实际切线 $X$。使用[混合余项 (1)](cross.md)、[实预解单腿 (1)–(5)](resolve.md)、[光向剖面插值 (1)–(3)](../shellflux/profile.md)、[软输出 (2)](soft.md)及各自候选前提。反轴分离用到 02 [自旋和低质量 (1)][spin]。本页以实预解正规化替代[多项式权版本](both.md)的热正规化，端点不再乘权。

## 结论

$y<z$ 取自相隔正距的两个有界横窗。$\eta$ 是其乘积内的光滑紧支测试，$\xi$ 取[混合余项](cross.md)的任一侧双楔测试，中心化且翻号偶。$f\in C_c^\infty(\mathbb R)$ 为实，$H_f=bG_f$。以 $P_i$ 表沿 $v$ 只移动第 $i$ 个点的荷，$P_y+P_z=b$。$\Psi_\eta$ 是共同 $u=v=0$ 的两点波，已去真空。固定整数 $j\ge4$，取 $q_j(t)=(1+t)^{-j}$，$d_j$ 如实预解稿，
$$
 {\cal V}_\epsilon(f)=
       \frac{\langle H_f\xi,q_j(\epsilon a)\Psi_\eta\rangle
               -\langle q_j(\epsilon a)\xi,H_f\Psi_\eta\rangle}
                            {j\epsilon}.
$$
有 $\gamma>0$，使
$$
 \boxed{\begin{split}
 {\cal V}_\epsilon(f)
      =\sum_{i=y,z}\left(
          -\langle\xi,\Psi_{\partial_i(f'(i)\eta)}\rangle
          +\left\langle\xi,d_j(\sqrt{2P_i/\epsilon})
                                       \Psi_{f''(i)\eta}\right\rangle
                         \right)+O_{\xi,f,\eta,j}(\epsilon^\gamma).
 \end{split}}                                                       \tag{1}
$$
对每个末项可在 $b,P_i$ 上按光滑正轴二幂段求和。所有这些配对在零端和无穷端均按严格幂绝对可和，系数换成一时还原 $\langle\xi,\Psi_{f''(i)\eta}\rangle$。这里的支撑和求和均在负阶图的测试之间，不声称对一般 Borel 乘子有同样结论。

令
$$
    \bar d_X(T)=\frac12+\frac1T\int_0^T A_X(e^{-\tau})\,d\tau .
$$
则有不带任何谱乘子的平均式，
$$
 \boxed{\begin{split}
   \frac1T\int_0^T {\cal V}_{e^{-\tau}}(f)\,d\tau
      =\sum_{i=y,z}\Big(
          -\langle\xi,\Psi_{\partial_i(f'(i)\eta)}\rangle
                +\bar d_X(T)\langle\xi,\Psi_{f''(i)\eta}\rangle\Big)
                                      +O_{\xi,f,\eta,j}(1/T).
 \end{split}}                                                       \tag{2}
$$
系数 $\bar d_X$ 与[线段斜率 (4)](slope.md)用的平均相同。仿射邻域时与 07 [两个端点的横移 (2)][affine] 同号。这里不假定 $\bar d_X(T)$ 收敛。

## 纵频的求和

写 $W_B=w(b/B)$ 为正轴二幂分割，每片支在 $[B/2,2B]$。测试 $\xi_B=W_B\xi$ 以纵推进换到
$$
        b'=b/B,\quad a'=Ba,\quad N'=BN,\quad k'=k ,
$$
其中 $N$ 保持 $a$。$\Psi_\eta$ 不变。由实预解稿的证明，其固定带估计在新单位只用 $a',b',k',N'$ 的固定阶图控制，亦即[反轴分离](apart.md)的 $\mathfrak p$。为应用群微分公式另需测试有 $b'Y$ 图，但主项和误差的常数不需要该图。具体地，微分后的左槽 $b'Y$ 在单腿配对 (3) 中已移给内磁波，分部后只需 $c_z$ 的光滑半范数及普通能量图。

新单位的上述范数在 $B\le1$ 时为 $O(B^\sigma)$，某个 $\sigma>0$，在 $B\ge1$ 时为 $O_n(B^{-n})$。对 $B\le1$，取任意平移及 $N$ 微分的 $\xi$，仍是双楔族的有限和。由软输出 (2)，加上推进 Gaussian 的全部指数矩，有共同的低 $b$ 正幂。微分打到 $w$ 上可用 $[N,b]=ik$ 和 $[N,k]$ 为常数乘 $a$，$N'$ 自带 $B$，不出现逆幂损失。$b'$ 的幂在该片受控。大端用任意阶平移图。$bY$ 的固定次微分在原单位亦有同一低端上盖，因 $bY$ 与 $b$ 对易。由此在 $B\ge\epsilon$ 应用实预解稿，热参数改为 $\epsilon/B$，前因子恰相消。总误差为某个严格正幂。

在 $B<\epsilon$ 时需要给出左侧商本身的界。以右腿为例，左边按[多项式权稿](both.md)的符号为
$$
      (j\epsilon)^{-1}
          \langle\xi_B,b\Delta_f(q_j(\epsilon a_z)-1)\Psi_\eta\rangle ,
       \qquad \Delta_f=G_f-f(y)-(Y-y)d_f .
$$
这里用了 $\Delta_f\Psi_\eta=0$。先取 $bG_f$ 和端点标量乘 $b$ 的项，换到新单位，$q_j((\epsilon/B)a_z')$ 在 $\mathcal E_{-s}$ 的图界为 $C(1+\epsilon/B)$，$2\beta-1<s<1/2$。这由 Fourier 平均光面位移群得出，群图界至多线性，$q_j$ 在负半轴光滑延拓使逆变换有有限一阶绝对矩即可。前因子 $B/\epsilon$ 足以抵消，测试一侧只需新单位固定阶的普通能量图。故总费用 $O(B^\sigma)$。

含 $bY$ 的一项**留在原单位**。有
$$
  \left\|(1+a)^{-1}\frac{q_j(\epsilon a_z)-1}{\epsilon}
                          \Psi_\eta\right\|_{\mathcal E_{-s}}\le C .
$$
把差商写成 $-j a_z\int_0^1 q_{j+1}(t\epsilon a_z)\,dt$。$a_z/(1+a)$ 保持该图，因 $a_z$ 从 $\mathcal E_{3/2}$ 到 $\mathcal E_{1/2}$ 有界，且逐 $a$ 纤维 $a_z=a G_{1-\chi_0}^{(a)}$。具体在正半阶图上乘子 $G_{1-\chi_0}^{(a)}$ 有 $C(1+a^{-1/2})$ 的纤维上盖，乘 $a/(1+a)$ 后一致；再插值、对偶。故把 $1+a$ 移给 $bY\xi_B$ 即有 $O(B^\sigma)$。$B<\epsilon$ 上这两个估计都按幂求和。右端各项用实预解稿的系数配对估计，$d_j(\sqrt{2B P'_i/\epsilon})$ 的界及固定阶对数导数界在一切尺度一致。

由此得到右腿和左腿的无权展开。按 $P_i$ 的分割，$P_i/B$ 低段还有实预解稿的正幂，故小到大各段的绝对和允许多带一份 $1+|\log P_i|$，换成一的识别亦可逐 $B$ 使用。

## 两腿合并和对数平均

两腿差与共同差的误差为[混合余项 (1)](cross.md)按 $t^{j-1} e^{-t}dt/\Gamma(j)$ 的积分，$t\epsilon>1$ 的多项式费用由指数尾吸收。还要考虑仿射插值 $A_f=f(y)+(Y-y)d_f$ 与 $q_j(\epsilon a)$ 的交换。直接微分给
$$
 \frac{1}{j\epsilon}[bY,q_j(\epsilon a)]=-ik q_{j+1}(\epsilon a),\qquad
             k\Psi_\eta=-i\Psi_{(\partial_y+\partial_z)\eta}.
$$
故插值部分在 (1) 中贡献 $-\sum_i\langle\xi,\Psi_{\partial_i(d_f\eta)}\rangle$ 加幂误差，正好把单腿的 $c_i=f'(i)-d_f$ 补到 $f'(i)$。这就证明 (1)。

最后由 $\mathfrak c_X$ 的定义和实热积分，
$$
       d_j(R)=\tfrac12+\int_0^\infty
                    \frac{t^j e^{-t}}{\Gamma(j+1)} A_X(t/R^2)\,dt .
$$
因 $A_X$ 及全部固定次对数导数有界，在 $P_i$ 的正紧二幂段上，对数平均与 $\bar d_X(T)$ 的差连同归一到该段的各固定阶导数，均为 $O((1+|\log P_i|)/T)$。这只用平移积分区间和 Gamma 权的绝对对数矩。上节的带上盖遂给 (2)。

**范围**　两式涉及双磁真空波与可用两楔代表的测试，不给未磨光算子 $[a,H_f]$ 的自伴域。对单一时间 $\epsilon$，系数仍可依赖两腿各自的纵频。也未把 $f$ 改为无界的整条抛物线。

[spin]: ../../20261211-ising-c4-02-entropy/vertex/spin.md
[affine]: ../../20261211-ising-c4-07-radial-comparison/wave/affine.md
