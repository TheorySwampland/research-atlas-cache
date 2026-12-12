# 无穷截口的共同等距逼近及位置测量

ising-max-10，Lacia。取[一般内部波 (1)–(2)](transfer.md)（4a666d7f）同一条实际切线的增广网，仍用该稿的奇正质量部分和候选输入。另用 02 [两相位 (2)](../../20261211-ising-c4-02-entropy/ray/chord.md)、03 [变形锥 (1)–(2)](../../20261211-ising-c4-03-even-channel/outgoing.md)、08 [单切线静止标架 (2)](../../20261211-ising-c4-08-even-spectrum/residue/marked.md)，所读 Git blob 依次为 9cc28c17、0d606d6f、0e03e2fe。位置测量的归一见 07 [角形状 (1)、(5)](../../20261211-ising-c4-07-radial-comparison/metric/shape.md)（cfdc1e92）。08 已证明复方向磁热波的位置极限，这里同时处理任意内部波与不同复参数。

## 共同的逼近

写 $\mathcal K$ 为内部空间，$E$ 为未来锥标准投影，$D$ 为标准部分内部模生成元，$d(x)=\exp(i\log x\,D)$。采用 03 [热收缩 (1)–(2)](../../20261211-ising-c4-03-even-channel/balance/analytic.md)（f0522747）的 $u=2$，有限和无穷截口算子分别写作 $V_t(b),A(b)$。$Q=\Lambda^2,\ H=M^2$。任取正半轴内紧支光滑概率密度 $h$。令
$$
   \xi_\tau=e^{-iQ/(4\tau)}e^{-i\tau H},\qquad
   L_t(x)=\xi_{t/(4x)}d(x)^*,\qquad
   J_t=\int_0^\infty h(x)L_t(x)\,dx:E\mathcal K\to\mathcal K .
$$
则对每个 $f\in E\mathcal K$ 和每个 $v\in\mathcal K$，
$$
   \boxed{\begin{aligned}
     \|J_t f\|&\longrightarrow\|f\|,\qquad
     \int h(x)\|(L_t(x)-J_t)f\|^2dx\longrightarrow0,\\
     \|V_t(b)v-J_t A(b)v\|&\longrightarrow0
                             \qquad(\Im b>0).
   \end{aligned}}                                                   \tag{1}
$$

事实上，按 02 的 (2)，任意 $L^1(dx\,dy)$ 权下
$\xi_{t/(4x)}^*\xi_{t/(4y)}$ 的平均强趋 $d(x)^*d(y)E$ 的同权平均。允许两端各乘一个强连续有界算子场，左场取伴随后也强连续即可在矩阵元中用简单函数逼近。用 $h(x)h(y)$ 即得第一式，第二式左边为 $\|f\|^2-\|J_t f\|^2$。

对正实 $y$，$V_t(y)=\xi_{t/(4y)}\xi_{2/(4y)}^*$。故
$\langle f,J_t^*V_t(y)v\rangle$ 在任意正实轴一次可积测试下趋于
$\langle f,d(y)E\xi_{2/(4y)}^*v\rangle=\langle f,A(y)v\rangle$ 的配对。左侧是上半面一致有界全纯函数的边值，任意序列的边值可取弱星收敛子列。极限仍是有界全纯函数的边值，且在正半轴已经确定，由边值唯一性得整个极限。内点取值用 Poisson 核。因而 $J_t^*V_t(b)v$ 弱趋 $A(b)v$。再由 03 的范数极限，展开平方得到末式。这个证明没有把正实轴上的平均替换为每个参数的强收敛。

## 位置和质量

记 $\mathcal P$ 为实线上均值零且有二阶矩的概率空间，距离用 $W_2$。写 $a_*p$ 表将 $p$ 的变量乘 $a$。内部位置概率 $\mu\in\mathcal P$，$\mu(x^2)=Q$。置 $\mu_t=(2/t)_*\mu$。标准输出按 $L^2(dr;\mathcal N_+)$ 表示，$\eta$ 为 08 单切线静止标架中的概率 $\nu_\infty$，与 $r$ 强交换，均值零、方差一。对任意 $G\in C_b(\mathcal P)$，
$$
 \boxed{\begin{aligned}
    \|G(\mu_t)J_t f-J_t G(r_*\eta) f\|&\longrightarrow0,\\
    \langle V_t(b)v,G(\mu_t)V_t(c)w\rangle
       &\longrightarrow\langle A(b)v,G(r_*\eta) A(c)w\rangle
                       \qquad(\Im b,\Im c>0).
 \end{aligned}}                                                     \tag{2}
$$

先说明第一式对 $G(p)=\int e^{iqu}p(du)$ 的情形。在 03 的 $2ab_{\rm ext}=k^2+M^2$ 规范，取 $b_{\rm ext}=2x$，面高 $t$，横向频率 $2q$。用 07 (5) 的推导，在任意正紧 $x$ 带和标准部分上有直积分强极限
$$
       e^{itH/(4x)}\mu(e^{2iq\,\cdot\,/t})e^{-itH/(4x)}
                \longrightarrow \eta(e^{iq(M/x)\,\cdot\,}).
$$
其中 07 使用伸缩平均处只需换用 03 变形锥强极限与 08 的同一枚切线标架。相位 $e^{-ixQ/t}$ 与 $\mu$ 交换，$d(x) M d(x)^*=xM$，$\eta$ 作用在静止重数上。代入输入 $d(x)^*f$，再取 $h$ 平均，即得所需。有限乘积也成立，因每个极限在标准部分，或直接迭用第一式。也可对 $q$ 积分取得任意光滑紧支位置窗。

还需 $G(p)=g(\sqrt{p(u^2)})$，$g$ 有界连续。这一类用[传递 (2)](transfer.md)，以 (1) 先代入 $f=A(b)v$ 的有限线性组合，允许 $b$ 不同。此类 $f$ 稠密，因为正实轴边值 $d(x)E\xi_{2/(4x)}^*$ 满射到 $E\mathcal K$，对所有内点值正交即对边值正交。由收缩得到
$$
       \langle J_t f,g(2\Lambda/t)J_t l\rangle
                           \longrightarrow \langle f,g(r)l\rangle
$$
对一切 $f,l$ 成立。对 $|g|^2$ 也用此式，展开平方即得第一式。

最后把 $\mathcal P$ 嵌入可数个光滑紧窗读数与 $\arctan\sqrt{p(u^2)}$ 的紧乘积，紧窗取一致稠密可数族并逐坐标归一化。到像的逆连续，因极限仍是概率时模糊收敛即弱收敛，另有二阶矩收敛即 $W_2$ 收敛。对固定 $f$，$J_t f$ 的这些读数的谱测度在紧乘积上弱收敛到 $f$ 的相应测度，由前述乘积式及多项式稠密即可。两端都集中在像上，于是在像上仍弱收敛，因相对开集是全空间开集的交。现对 $G,\ |G|^2$ 用该结论并极化，再展开平方，得第一式。第二式来自 (1)。若只压在固定自旋，$\eta$ 的单次采样才可换成 $2\,du/(\pi(1+u^2)^2)$，(2) 不作这一步。
