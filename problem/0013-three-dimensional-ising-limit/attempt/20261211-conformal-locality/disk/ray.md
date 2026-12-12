# 共同光荷与单轴光荷在一条射线上的绝对差

Lacia。题定实际切线 $X$。使用[热响应的零端判据 (1)–(3)](germ.md)、t16y [全向共同谱 (1)–(2)][band]、12 [上端三角式 (1)–(2)][triangle]、02 [射线稿的固定点两荷][ray]及其候选输入。用 02 的时间单位 $2ab=m^2+k^2$。令
$$
 \begin{gathered}
   A=b(Y^2+\Lambda^2)/\sqrt2,\qquad
   B=a(Y_-^2+\Lambda_-^2)/\sqrt2,\qquad
   \eta_\epsilon=e^{-a-\epsilon b}\Phi_X,\quad 0<\epsilon\le1 .
 \end{gathered}
$$
$A,B$ 为两相反方向的抛物线荷。$Y=i\partial_k$ 保持 $b$，$Y_-=i\partial_k$ 保持 $a$，各自在自己的适配标架。$\Phi_X$ 为磁列质量常波。写 $P$ 为对**全部方向**的同上界谱投影取交得到的非负算子，各方向按 $A,B$ 的同一常数归一。还可取只在两方向上作交的 $P^\circ$，
$$
      \mathbf1_{P^\circ\le u}
             =\mathbf1_{A\le u}\wedge\mathbf1_{B\le u}.
$$

## 逐条判定

$C=P$ 或 $C=P^\circ$，定义
$$
      L_{X,C}(\epsilon)=\langle\eta_\epsilon,C\eta_\epsilon\rangle
                              -\langle\eta_\epsilon,A\eta_\epsilon\rangle .
$$
$C$ 与 $A$ 无需对易。$L_{X,C}$ 非负且有限，满足
$$
 \boxed{\qquad
        \liminf_{\epsilon\downarrow0}L_{X,C}(\epsilon)=0
             \quad\Longleftrightarrow\quad
                   X\text{ 的整场律伸缩固定} .
       \qquad}                                                       \tag{1}
$$
固定时 $L_{X,C}(\epsilon)\le C_X\epsilon^{1-d}$，$d$ 是该条磁维数。因而若 $X$ 非固定，**从同一条 $X$ 内**取任意趋零的 $\epsilon$，差有严格正下盖。未要求在别的尺度聚点上也非固定。有限性用全向共同谱的热尾，将 $\eta_\epsilon$ 换到时间轴热磁点，固定的 Lorentz 变换至多把共同预算乘固定常数。

## 锐带的单边包含

以下实际上只要有一份谱族 $E_C(u)\le E_A(u),E_B(u)$，其中 $E_D(u)=\mathbf1_{D\le u}$。设沿一列的差趋零。由谱积分，
$$
     \int_0^\infty\|(E_A(v)-E_C(v))\eta_\epsilon\|^2dv
                                =L_{X,C}(\epsilon).
$$
对 $u>0$ 和任一光滑实窗 $\chi$ 支在 $[0,u)$（允许在零处不为零），
$$
     \|\mathbf1_{B>u}\chi(A)\eta_\epsilon\|
                     \le\|\chi'\|_2\,\sqrt{L_{X,C}(\epsilon)} .     \tag{2}
$$
只要把谱积分中的 $E_A(v)$ 换成差，因 $E_C(v)$ 已被左侧高带杀掉。这与 02 [谱族下盖 (6)][flag] 同理，保留了高带对角阈值。

令 $y=k/a$，以 $n$ 对它作酉 Fourier 变换。单磁投影 $\Pi$ 与 $a,n$ 强对易，且
$$
           B=\frac1{\sqrt2}\left(\frac{n^2}{a}+a\Lambda_-^2\right)
                       \ge\frac{n^2}{\sqrt2 a},
$$
右边是强对易的下盖。固定正紧区间 $J_0$ 和 $I$，依次截 $a,m$。任取 $w(a,n,m)$ 光滑紧支于此及 $|n|>R$，$R\ge1$。令 $u=R^2/(2\sqrt2\max J_0)$。此时 $e^{-a}\Pi w$ 支在 $B>u$ 的意义是把 $w$ 先作 $n$ 的逆变换，再等距嵌入物理单磁列。因 $n^2/(\sqrt2 a)$ 的下盖即可，未把 $\Pi$ 移过 $B$。故对任意上述 $\chi$ 有
$$
          \langle w,e^{-a}\Pi\chi(A)\eta_0\rangle=0,\qquad
                      \eta_0=e^{-a}\Phi_X .                         \tag{3}
$$
去 $\epsilon$ 及未涂抹的读数用下面的分片说明。

## 高频横带必有 Gaussian 尾

令 $I_D=\{D^2\le b<4D^2\}$，$D$ 跑二幂。存在 $c>0$ 使
$$
             \|\mathbf1_{I_D}e^{c A}\eta_0\|
                       \le C\sqrt{K_X(1/D)}.                        \tag{4}
$$
因 $A$ 保持 $b$，在每个 $b$ 上只要对 $e^{-k^2/(2b)}$ 的 Fourier 像付 $e^{c bY^2/\sqrt2}$，对 $J[e^{-m^2/(2b)}]$ 付 $e^{c b\Lambda^2/\sqrt2}$。前者为普通 Gaussian，范数 $O(b^{1/4})$；后者用[磁长度支撑 (2)–(3)](../light/scalar.md)的余弦热分片，长度 $2^j/\sqrt b$ 上先有 $C e^{-c_0 4^j}\sqrt{K_X(1/\sqrt b)/\sqrt b}$。取小 $c$ 即可。测试的 $b$ 下端有正距，$D$ 大时 $b\asymp D^2$ 迫使 $|y|\asymp D$，故
$$
      \|\mathbf1_{I_D} e^{-a} w\|
           \le C_{J_0,I}(1+D)^{-2}\|w\|_{H_n^2(L^2_{a,m})}.
$$
右边是两次普通 Fourier 权。两界乘积可和，故 (2) 作测试后可去 $\epsilon$ 得 (3)。取 $\chi(x)=x$ 于 $0\le x\le u/2$，支到 $3u/4$，且 $|\chi(x)|\le x$。由 (3) 可将 $A$ 换成 $A-\chi(A)$，按 (4) 拿出 $C e^{-c' R^2}$，得到
$$
        |\langle w,\widehat F\rangle|
           \le C_{J_0,I} e^{-c' R^2}\,
                                \|w\|_{H_n^2(L^2_{a,m})},           \tag{5}
$$
其中 $F$ 如[零端稿 (1)](germ.md)。$da\,d\rho_X$ 是这里横频变换后余下的测度。测试在 $a,m$ 上只需平方可积，因两份上盖对这些变量不取导数，可以先略放大正紧带，再作稠密逼近。

对 $\widehat F$ 用单位长度光滑分割。在 $|n|\le2$ 也有不带小量的同一估计，由 (4) 直接给出。对每一片作逆变换，在复 $y$ 紧集上，测试 $e^{iny}$ 乘该片窗的 $H_n^2$ 范数至多 $C_y e^{(|j|+2)|\Im y|}$，$j$ 为片中心。故 (5) 给 $L^2_{a,m}$ 值整延拓。由[零端稿 (3)](germ.md) 得 $X$ 固定。

## 固定点

在 $\eta_{r,s}=e^{-ra-sb}\Phi_X$ 的闭张成上，所引 02 射线稿已给 $A,B$ 约化且强对易。由 12 上端三角式，$A\le u,\ B\le v$ 的共同带落在 $P\le u+v$。取该约化块内的联合谱小矩形，然后在开三角形 $u+v<w$ 内穷尽，得
$$
       \mathbf1_{\{A+B<w\}}\ \le\ \mathbf1_{P\le w}
$$
左边在该块外补零。由谱积分，$L_{X,C}(\epsilon)\le\langle\eta_\epsilon,B\eta_\epsilon\rangle$。固定点热公式
$e^{-lB}\eta_{r,s}=(1+\sqrt2 l s)^{-d}\eta_{r,s/(1+\sqrt2 l s)}$
在 $l=0$ 求导，其二次型上盖为 $C_d\epsilon\|\eta_\epsilon\|^2$，而 $\|\eta_\epsilon\|^2\asymp\epsilon^{-d}$。这证明反向。

[band]: ../../20261211-scale-rigidity/traceprobe/band.md
[triangle]: ../../20261212-ising-12-scale-flow/cone/triangle.md
[ray]: ../../20261211-ising-c4-02-entropy/vertex/ray.md
[flag]: ../../20261211-ising-c4-02-entropy/vertex/flag.md
