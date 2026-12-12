# 任意一维位置读数逼近最优值也迫使全场固定

ising-max-10，Lacia。题定三维最近邻单位耦合、精确临界、零场、无限体积自由态的任一实际切线 $X$，$K_X(1)=1$。使用增广网全翻号奇正质量内部空间。采用 02 [投影代价 (1)–(3)](../../20261211-ising-c4-02-entropy/glancing/channel.md)、[普通共线 (1)](../../20261211-ising-c4-02-entropy/glancing/ordinary.md)（Git blob 511d15c4、d38ee653）及本端[有限采样的链式](channel.md#逼近与零端)。原真长度判据已有 08 [逆矩 (2)–(4)](../../20261211-ising-c4-08-even-spectrum/charge/string.md)及[取等 (1)](../../20261211-ising-c4-08-even-spectrum/charge/saturate.md)（dd379728、247d9575）。此处允许每次趋近最优值时换一份读数，分布可以有原子及奇异连续部分。保留所引候选前提。

## 上界与刚性

取任意固定 $z>0$，写
$$
     H=M^2,\quad L=H+z,\qquad U=L^{-1}\Phi,\quad V=L^{-2}\Phi,
     \quad N_j=\int (m^2+z)^{-j}d\rho_X(m),\qquad
     C=N_3-N_2^2/N_1 .
$$
$\Phi$ 是单磁点。内积加下标 $L$ 表示用 $L^{1/2}$ 的图。令 $\mathcal P$ 表均值零实线概率，二阶矩有限，距离 $W_2$。取任意
$$
       a:\mathcal P\longrightarrow[0,\infty),\qquad
       a(\delta_0)=0,\qquad \operatorname{Lip} a\le1.
$$
在位置概率 $\mu$ 上读 $a=a(\mu)$，记 $p_a$ 为 $U$ 对 $a$ 的谱测度，**未**归一，总量 $N_2$。$P_a(s)=p_a((s,\infty))$。总有 $0\le a\le\Lambda$。则
$$
 \boxed{\begin{aligned}
     P_a(s)ds&=h_a(s)dp_a(s),\qquad
            h_a\ge0,\qquad C(a):=\int h_a^2\,dp_a\le C,\\
     \int(\Lambda-a)\,d\langle U,E_\mu U\rangle
                &\le\sqrt{N_2}\sqrt{C-C(a)} .
 \end{aligned}}                                                     \tag{1}
$$
$E_\mu$ 是整份位置概率的谱分解。特别地，$h_a=0$ 于 $p_a$ 的奇异部分，绝对连续密度 $p'_a$ 在 $P_a>0$ 处 Lebesgue 几乎处处严格正。$C(a)=\int_{\{P_a>0\}} P_a^2/p'_a\,ds$。有
$$
 \boxed{\qquad
          \sup_{a} C(a)=C
             \quad\Longleftrightarrow\quad
             X\text{ 的整场律伸缩协变}.
      \qquad}                                                       \tag{2}
$$
没有把 $a$ 预先限制为真长度的函数或假设其为一次齐次。若达到上界，该读数在 $U$ 上必几乎处处等于真长度。

## 只需一份导数压缩

给实光滑紧支 $g$ 于闭半轴，置 $f(r)=\int_0^r g(s)ds$。有
$$
  \boxed{\begin{aligned}
       \langle U,f(a)U\rangle_L&=0,\qquad
              \|f(a)U\|_L^2\le\int |g|^2dp_a,\\
       \big|\langle\Lambda U,f(a)U\rangle_L\big|
              &\le\int |g|dp_a .
  \end{aligned}}                                                     \tag{3}
$$
先对由有限个光滑有界位置读数的多项式 $A$ 作 $a$，要求 $A(\delta_0)=0,\ \Gamma(A)\le1$，可取 $f$ 的任一光滑延拓。按 02 [源消去与一阶型 (2)](../../20261211-ising-c4-02-entropy/front/variance.md)（a77af467），$\langle\Phi,f(A)U\rangle=0$，且
$\|f(A)U\|_L^2=\langle U,f'(A)^2\Gamma(A)U\rangle$。具体每个 $\mu(\psi)-\psi(0)$ 消去 $\Phi$，因 $\mu(x)=0$，在长度短带上它至多为常数乘 $Q=\Lambda^2$。乘积和光滑合成用一阶图连同双交换逼近。交叉项由内部实性和 $\Gamma(\Lambda)=1$ 给出
$\langle U,f'(A)\Gamma(\Lambda,A)U\rangle$，其中 $|\Gamma(\Lambda,A)|\le1$。可先取光滑长度窗逼近 $\Lambda$，由 02 投影代价稿的 (3) 及 $Q U$ 有界范数传递。

一般 $a$ 先上端截断，再用报告稿的 $k$ 次经验概率、卷积及张量逼近。$a(p_x)$ 在 $k$ 点变量的 Lipschitz 常数至多 $1/\sqrt k$，故 $\Gamma(A)\le1+o(1)$，并可在每层减去 $A(\delta_0)$，不改梯度。各极限依次在普通范数中收敛，因 $f,g$ 有界连续。$f(A)U$ 在图中有界，故在图中弱收敛，得 (3)。同式也可用于有界光滑 $f$、$f(0)=0$、导数有界的情形，先作大端光滑逼近。记
$$
      T_a g=f(a)U .
$$
(3) 使之延成从 $L^2(p_a;\mathbb R)$ 到图内 $U$ 正交补的收缩，后一项保留 $L^1$ 上盖。

## 由最优读数回到真长度

令 $Y=V-(N_2/N_1)U$，则 $\|Y\|_L^2=C$。对上述 $g$，
$$
      \langle Y,T_a g\rangle_L
             =\langle U,f(a)U\rangle
             =\int g(s)P_a(s)ds .
$$
取 Riesz 代表 $h_a=T_a^* Y$ 即得 (1) 首行，包含 $p_a$ 在零有原子的情况。又
$$
      \|Y-T_a h_a\|_L^2\le C-C(a),\qquad
      \langle\Lambda U,Y\rangle_L=\langle\Lambda U,U\rangle,\qquad
      \|\Lambda U\|_L^2=N_2 .
$$
由 (3) 的交叉项，
$\langle\Lambda U,T_a h_a\rangle_L\le\int h_a dp_a=\int s dp_a(s)$，
故得 (1) 次行。这里需要尾测度的正性。

若有一列 $C(a_i)\to C$，则在 $U$ 的位置概率谱上 $a_i\to\Lambda$ 于一次均值。取非负光滑紧支 $g_i$ 逼近 $h_{a_i}$，误差在 $L^2(p_{a_i})$ 趋零。记 $f_i$ 为从零积分的原函数。则
$$
               f_i(a_i) U\longrightarrow Y
                                      \quad\text{在 }L\text{ 图中}.
$$
在 $U$ 的位置循环空间中，$Y$ 因而对应某个有限随机变量。可取子列使上述两个收敛在同一谱上几乎处处成立。对有界递增函数 $\arctan f_i$ 再取子列，使其在正有理数上全部收敛。从左右有理点夹住可知，除一个可数集外，任意 $r_i\to r>0$ 时 $\arctan f_i(r_i)$ 都趋于同一单调极限在 $r$ 处的值。$U$ 的**真长度**分布绝对连续且在零无质量，故 $Y$ 对应的随机变量是 $\Lambda$ 的函数。用 $\tan$ 恢复时只用已知的几乎处处有限性。因此 $V$ 在 $U$ 的普通长度循环闭包中。02 普通共线 (1) 迫使 $X$ 整场伸缩固定。反向由原长度判据，在 $a(p)=\sqrt{p(x^2)}$ 达到上界。证毕。

证明没有从 $a_i\to\Lambda$ 本身推断读数的条件期望连续性。允许 $f_i$ 发生陡变，用的是正导数及真长度的无原子性。
