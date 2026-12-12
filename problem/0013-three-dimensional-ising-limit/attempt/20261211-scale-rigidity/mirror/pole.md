# 真应力方向在混合迹内波上的严格余项

用[双应力硬点 (1)](hard.md)，另用 07 [混合迹 (1)][mixed]、[同向收缩 (1)][parallel]、[全角动量硬界 (4)–(5)][contact]各自候选前提。**此页进一步取伸缩不变概率上的内部直积分**，并用 08 [静止质量标签][label]。不把不变概率当成已覆盖任意切线。无不变概率的逐条角估计见[上页](hard.md)。

## 主式

<!-- dag
id: mirror-mixed-trace
claim: 在三维实际磁切线的伸缩不变概率直积分上，混合迹内波 ν(q)L_q 在输出质量至多一时，等于有界实系数 u_X(q) 乘真实应力波 c=t+ℓ/2 加严格正幂误差，系数允许依切线。由同向收缩及任一固定阶零轴动量导数，另得两族预解幂波低质量范数至多硬频率的任意正小幂。
use: [mirror-double-shear, ../../20261211-ising-c4-07-radial-comparison/global/mixed.md#公式, ../../20261211-ising-c4-07-radial-comparison/metric/parallel.md#结论]
-->

沿用 07 单位，
$$
 \begin{gathered}
     c=t+\ell/2,\qquad A(q)=\int e^{iqx}\mu(dx),\qquad
     \nu(q)=1-A(q),\\
     h_q(m)=\frac{q^2}{m^2+q^2},\quad
          L_q=\ell(1-h_q)\quad\text{在 }\Lambda>0\text{ 上},\qquad
     P=\mathbf1_{0<M\le1}.
 \end{gathered}
$$
$m$ 为输入质量，$M$ 为输出质量，$t,\ell$ 是静止剪切与迹的真空标签。$c f=J_c[f]$，$\ell f=J_\ell[f]$。$L_q$ 本身未作全质量普通向量，乘 $\nu(q)$ 后才用，见[混合迹稿末段][mixed]。$q$ 可为正、负，$|q|\ge2$。有候选
$$
 \boxed{\quad
    \|P(\nu(q)L_q-u_X(|q|)c1)\|\le C |q|^{-\delta},
                      \qquad |u_X|\le C,\quad \delta>0 .
     \quad}                                                         \tag{1}
$$
这里 $u_X(|q|)=2a_X(|q|)-1$，以[上页 (1)](hard.md#估计)的实际系数在物理切线直积分中逐纤维相乘。全质量上 $c1$ 是形式波，仅在有限质量带读取。未用某个共同标量替代这份依切线的系数。取奇部特别得到
$$
                \left\|P\mu(\sin(qx))L_q\right\|
                                  \le C |q|^{-\delta}.              \tag{2}
$$
两式中的 $P$ 可换成任意固定 $0<M\le B$，常数可依赖 $B$。

此外，对任意固定整数 $j\ge1$、$\epsilon>0$，
$$
 \boxed{\quad
     \|P A(q)c h_q^j\|+
     \|P A(q)\ell [h_q^j(1-h_q)]\|
                       \le C_{j,\epsilon}|q|^\epsilon .
      \quad}                                                        \tag{3}
$$
这些波的未压缩输入范数为 $O_j(\sqrt{|q|})$。没有声称 (3) 已给有界主项或按 $j$ 的可求和常数。

## 物理槽到内部质量

在 $n,\bar n,e$ 标架取 $p=a n+b\bar n+v e$，$k=\lambda n+q e$，
$$
              z=-(p-k)^2=q^2+2b\lambda-M^2-2vq,\qquad r=\sqrt z.
$$
读 $1\le b\le2, |v|\le1$ 且 $0<M\le1$，使全部输出落在固定普通能带中。$q$ 大且 $\lambda$ 在零附近时 $z>0$。按 07 的两式，
$$
 \begin{aligned}
 \mathcal U_{nn,nn}
       &= \tfrac12 b^4 A(q)c[(m^2+z)^{-1}],\\
 2\mathcal U_{nn,\Theta}/b^2
       &= c1-\ell(1-h_r)+\nu(q)L_r .
 \end{aligned}                                                       \tag{4}
$$
第二式中未乘 $\nu$ 的 $\ell(1-h_r)$ 在**输出**有限质量带读取。若[混合迹稿][mixed]以垂直第二动量的另一根零轴书写，可按该稿的换轴取 $e'=e+\theta n,\ n_+=\bar n+\theta e+\theta^2 n/2$，使 $v=q+\theta b+r$。$n$ 适配的内部标架不变，第二槽取迹无需改变极化。两式先在质量下端远离零的紧带使用。$z/q^2$ 在固定正紧区间，代入输出参数的普通范数可在该参数的稍大区间作 Fourier 级数分离，或按下段直接展开。没有把 $A(q)$ 与质量谱投影交换。

置 $\lambda=0$。将 $z$ 换成 $q^2$ 后，第二式中 $\nu(q)L_r$ 的误差为 $O(|q|^{-1/2})$。确实 $L_r-L_q=-\ell(h_r-h_q)$ 在正长度上，$z/q^2-1=O(1/|q|)$，而每个固定阶的归一参数导数波有 $C\sqrt{|q|}$ 上界。精确地，在 $q^2$ 展开 $(m^2+z)^{-1}$ 的几何级数，输出乘子 $((q^2-z)/q^2)^k$ 在作用 $A(q)$ 或 $\nu(q)$ 后再乘，$k\ge1$ 时总费用至多 $C\sqrt{|q|}\sum_{k\ge1}(C'/|q|)^k$。$\ell(1-h_r)$ 在输出带中另有 $O(q^{-2})$ 上盖。用 $T_{nn}\Omega=b^2 c1$ 代入[双应力硬点 (1)](hard.md#估计)，因 $b$ 在给定盒内有正下界，$db\,dv/b$ 的体积是固定正数，即得 (1)。对小的有界 $q$ 区间可只用原波上盖，系数取同一有界延拓。送质量下端至零用单调收敛即可，所有误差都不依赖下端。

对第一式求 $j-1$ 次 $\lambda$ 导数，得到
$$
       \tfrac12 b^4 (j-1)!(-2b)^{j-1}
                            A(q)c[(m^2+z)^{-j}].
$$
对第二式求 $j$ 次导数，得到
$$
       (-1)^{j+1} j!(2b)^j
                    A(q)\ell\left[\frac{m^2}{(m^2+z)^{j+1}}\right].
$$
确实第二式的非常数项求导后只有 $1-\nu(q)=A(q)$ 乘输入质量波。不需要对 $q$ 方向的内部测度作任何微分。乘 $q^{2j}$，由[硬点 (1)](hard.md#估计)得到 $O_{j,\epsilon}(|q|^\epsilon)$，再将 $z$ 换回 $q^2$ 仍只多 $O_j(|q|^{-1/2})$，上面级数只多 $k$ 的固定幂。于是得 (3)。关于参数的等式可在固定 $\lambda$ 开区间按普通导数读取，因 (4) 的内波在该区间强光滑，实际核亦有 07 的[强光滑代入][contact]。

## 两份接触的合并

记 $s_q(m)=qm/(m^2+q^2)$，$w$ 为另一剪切标签。02 [长度核 (1)–(3)][zero]在正长度给出
$$
   Z_{-q}= Z-t h_q-w s_q=-\tfrac12 L_q-c h_q-w s_q .
$$
于是与 07 已知的[全角动量接触 (4)–(5)][contact]相加，$q>0$ 时有
$$
      \left\|P\left(A(q)(c h_q+w s_q)
              -\left(\tfrac34+\tfrac{u_X(q)}2\right)c1\right)\right\|
                                   \le C q^{-\delta'}              \tag{5}
$$
对某个 $\delta'>0$。计算是
$\nu(q)Z_{-q}=-\nu(q)L_q/2-(c h_q+w s_q)+A(q)(c h_q+w s_q)$，
在低输出质量 $c h_q+w s_q=c1+O(1/q)$，又有 $P(\nu(q)Z_{-q}+c1/4)=O(q^{-\delta'})$。上一条接触在 07 已有，本页只增加混合迹后可分出的新组合。对负 $q$ 可同时反射横坐标令 $w$ 变号。尚未由 (1)–(5) 决定 $u_X$ 或消去迹标签。

[ward]: ../../20261211-ising-c4-07-radial-comparison/metric/double.md
[parallel]: ../../20261211-ising-c4-07-radial-comparison/metric/parallel.md#结论
[mixed]: ../../20261211-ising-c4-07-radial-comparison/global/mixed.md#公式
[contact]: ../../20261211-ising-c4-07-radial-comparison/chart/hard.md#全角动量的低质量极限
[label]: ../../20261211-ising-c4-08-even-spectrum/average.md
[zero]: ../../20261211-ising-c4-02-entropy/contact.md#零质量边界值
