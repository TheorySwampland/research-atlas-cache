# 一个逆矩等号恢复整份单磁空间

Lacia，ising-c2-08。模型和候选前提沿用[归一磁波 (1)–(5)](metric.md)、[点源配对 (1)–(7)](../screen/source.md)及 03 [两种损失 (1)–(5)](../../20261211-ising-c4-03-even-channel/rellich.md)。固定三维临界 Ising 的一枚实际切线，只在内部奇空间工作，无需伸缩平均。以下加强点源配对 (7) 的**等号情形**。只测试一枚单位预解波自身，所用长度是实际的 $\Lambda$。

参看 t16y [一次自由变分取等 (1)–(2)](../../20261211-scale-rigidity/lacunary/reduce.md)。该稿已由零频调和初值的径向变分取得单磁约化，并用 Volterra 迭代证循环性。本页以正参数预解波的逆矩等号为出发点，直接在概率密度上做同类迭代。这里不输入无穷远磁源、历史界或全重数的调和初值。

## 矩阵和等号

记
$$
   L=H+z,\quad U=J[(m^2+z)^{-1}],\quad
   S=\int\frac{d\rho_X(m)}{m^2+z},\quad P=\|U\|^2,\quad
   N=\|L^{-1/2}U\|^2,\quad f=U/\sqrt P,\quad g=\partial f,
       \qquad \partial=z\,d/dz .
$$
$z>0$。记 $R=zN/P,\ R_*=z(N/P-P/S),\ G=\|g\|^2$。写 $p(r)dr$ 为 $\Lambda$ 在 $f$ 上的概率，$F(r)=\int_r^\infty p(s)ds$，$b=\sup\operatorname{supp}p$。按点源配对稿 (6)，$p>0$ 几乎处处于 $(0,b)$，$1/p$ 从零到任一内点可积。$\partial F$ 在**固定实际长度**上对参数求导。则
$$
 \boxed{\quad
     B=
     \begin{pmatrix}R_*&-2G\\-2G&2G-\partial G\end{pmatrix}
       -z\int_0^b
         \frac1{p(r)}
              \binom{F(r)}{\partial F(r)}
                      \begin{pmatrix}F(r)&\partial F(r)\end{pmatrix}dr
              \ \ge\ 0 .
       \quad}                                                       \tag{1}
$$
本页主结论如下。若只在**一个** $z$ 有
$$
                    B_{11}=R_*-z\int_0^b F^2/p\,dr=0,                \tag{2}
$$
则在同一条切线有以下性质。

* 单磁子空间 $\mathcal H_{\rm m}=\operatorname{ran}J$ 恰等于 $\mathcal L_f=\{a(\Lambda)f:a\in L^2(p\,dr)\}$，因而约化真实长度。这个子空间上 $\Lambda$ 是单重谱。
* 在 $a\mapsto a(\Lambda) f$ 的等距表示中，令 $Vh(r)=\int_0^r h(s)ds$。有
  $$
   \boxed{\quad
      K=L^{-1}|_{\mathcal H_{\rm m}}
          =\frac P S |1\rangle\langle 1|+V V^*,
       \qquad
        (V^* a)(r)=\frac{\int_r^b a(t)p(t)dt}{p(r)} .
       \quad}                                                       \tag{3}
  $$
  特别地，$a(\Lambda)f$ 在质量型域当且仅当 $a=a_0+Vh,\ h\in L^2(p\,dr)$，这时
  $$
        \|L^{1/2}a(\Lambda)f\|^2
                       =(S/P)|a_0|^2+\int_0^b|h|^2p\,dr .           \tag{4}
  $$
* 对每个 $t>0$，03 的点源族 $\ker\overline{\Lambda(H+t)}$ 压到单磁子空间后恰为 $U_t$ 的倍数。故该稿 (1) 的第一种损失在所有参数上消失。
* 在每个 $t>0$ 重作 (1)，都有 $B=0$。允许 $b=\infty$，也不需要预设 $p$ 连续。

另有归一磁波稿 (3) 中平方余项 $J_X(z)$ 的精确分解，
$$
 \boxed{\quad
     J_X(z)=B_{22}+z\int_0^b
                      \frac{(\partial F+r p/2)^2}{p}\,dr .
       \quad}                                                       \tag{5}
$$
右侧积分项就是把 $\Lambda$ 换成 $\sqrt z\,\Lambda$ 后，归一波在长度半轴上的概率输运速度平方。故若已知 (2)，还需控制这个尺度导数。一般情形允许导数恒零、$B_{22}$ 严格为正。

## 投影

以下省略作用于 $\Lambda$ 的标记。用 $L^2_p$ 表 $L^2((0,b),p\,dr)$，在底空间作运算时把 $a$ 写成 $a f$。由点源配对 (1)、(4)，有等距映射
$$
      T:L^2_p\longrightarrow\mathcal K,\qquad
                       T h=L^{1/2}(Vh)f .
$$
它的像垂直于 $L^{1/2}f$，因为预解源在零长度。记
$$
        u=\sqrt z(L^{-1/2}f-(P/S)L^{1/2}f),
          \qquad v=2\sqrt z L^{-1/2}g .
$$
$g=(R-zL^{-1})f$，$g\perp f$。两向量的实 Gram 矩阵就是 (1) 的第一项。末格用 $\partial(zL^{-1})=zL^{-1}(1-zL^{-1})$，得 $\partial G=2G-4z\langle g,L^{-1}g\rangle$。在实 $h$ 上先按实 Hilbert 空间投影，换积分次序即得两份投影坐标为 $\sqrt z F/p,\sqrt z\,\partial F/p$，因 $\partial F(r)=2\Re\langle g,\mathbf1_{\Lambda\ge r}f\rangle$。先在内紧支光滑测试上计算，等距性给有界延拓。故 (1) 是两份剩余向量的实 Gram 矩阵。对第一份坐标即便取复测试也成立。

归一磁波稿 (3) 的平方向量正好为
$$
             v+\tfrac14\sqrt z L^{1/2}\Lambda^2 f
                      =v+T(\sqrt z\, r/2).
$$
由此得 (5)。如对 $\sqrt z\,\Lambda$ 写尾 $\widetilde F_z(x)=F_z(x/\sqrt z)$，则 $\partial\widetilde F_z(x)=(\partial F_z+r p_z/2)(x/\sqrt z)$，按分布或在长度上几乎处处成立，概率密度另多因子 $z^{-1/2}$。所以 (5) 的积分为 $\int(\partial\widetilde F_z)^2/\widetilde p_z$，这里不需要另行选取最优输运流。

## 从一个原函数到全部原函数

假定 (2)。由 $u=T(\sqrt z\,F/p)$，有
$$
    h=V(F/p),\qquad h f=L^{-1}f-(P/S)f,\qquad
               g=(R_*-z h)f .                                      \tag{6}
$$
此刻尚不能把 $L^{-1}$ 在 $\mathcal L_f$ 上任意作用。取实或复 $\sigma\in C_c^\infty(0,b)$，$k=V(\sigma h')$。关键是全空间的普通向量恒等式
$$
                 L(kf)=(\sigma-\sigma'h')f .                        \tag{7}
$$
取 $h_n=V d_n$，$d_n$ 为内紧支光滑函数且在 $L^2_p$ 逼近 $h'$，$k_n=V(\sigma d_n)$。径向双重对易子给
$$
        [L,k_n]=\sigma[L,h_n]-\sigma'd_n .
$$
这由点源配对稿 (3) 证明中的链式公式得，先把共同径向坐标在内紧段外截成常数。各原函数在零附近恒零，故对 $f$ 有
$$
              L(k_n f)=\sigma L(h_n f)-\sigma'd_n f
$$
于质量型反对偶。由 $T$ 的等距性，两枚原函数乘 $f$ 均在质量图收敛。$\sigma$ 保持质量型域，按 (6) 且 $\sigma L f=0$，极限右端恰为 (7) 的通常向量。这证明 (7) 及其算子域，无需对 $p$ 微分。

函数 $\sigma-\sigma'h'$ 在 $L^2_p$ 中张成常数正交补的稠密子空间。首先其乘 $p$ 后为 $-(\sigma F)'$。若 $a\in L^2_p$ 与所有这些函数垂直，分布意义下
$$
                         (a F)'=-a p .
$$
这里 $a$ 局部可积由 $1/p$ 局部可积得到。故 $a F$ 有局部绝对连续代表，除以每个内紧段有正下盖的 $F$ 得 $a'=0$。这也说明有限右端没有多出一份自由边界值。

由 (7)，$L^{-1}$ 将这些函数乘 $f$ 送到 $\mathcal L_f$，而且 $V^*(\sigma-\sigma'h')=\sigma h'$。对常数用 (6) 及 $V^*1=F/p$。故 $\mathcal L_f$ 约化 $L^{-1}$，并在其上有 (3)。等式 (4) 可由有界算子
$$
   (a_0,h)\longmapsto (P/S)^{1/2}a_0+Vh
       \quad\text{从 }\mathbb C\oplus L^2_p\text{ 到 }L^2_p
$$
的极分解得到。它单射，因为原函数在零点取零且在每个内段绝对连续。乘自身伴随即 (3)，具有稠密像。故值域恰为 $\operatorname{ran}\sqrt K$，极分解中的酉因子给出图范数。

## 循环性和其它点源

$f$ 的 $L^{-1}$ 循环子空间恰为 $\mathcal H_{\rm m}$，因质量坐标上 $(m^2+z)^{-1}$ 单射且磁波处处非零。因此只须证明 (3) 中常数是循环向量。若有正交补，在其内截取 $K\ge\epsilon>0$ 的非零 $a$。令 $a_n=K^{-n}a$，有 $\int a_n p=0$ 及 $\|a_n\|_p\le\epsilon^{-n}\|a\|_p$。于是
$$
              a_n(r)=-\int_0^r\frac{ds}{p(s)}
                              \int_0^s a_{n+1}(t)p(t)\,dt .
$$
对任一 $c<b$ 令 $\ell(r)=\int_0^r p^{-1}$。先估 $\sup_{r\le c}|a_n(r)|\le\ell(c)\epsilon^{-n-1}\|a\|_p$。再从 $a_n$ 到 $a_0$ 迭代，每一步内部积分用 $[0,s]$ 上确界与 $\int p=1$，外部积分按 $d\ell$。得 $\sup_{r\le c}|a(r)|\le\ell(c)^{n+1}\epsilon^{-n-1}\|a\|_p/n!$。故 $a=0$，矛盾，循环性成立。

若 $y\in\ker\overline{\Lambda L}$，则用 (7) 有
$$
       \langle y,(\sigma-\sigma'h')f\rangle=0 .
$$
确实 $k$ 在零附近取零、有界，$\Lambda^{-1}k f$ 是普通向量。可用 $y_n\to y,\ \Lambda L y_n\to0$ 在初始域中先配 $(k f,L y_n)$。由稠密性，$y$ 在单磁子空间上的投影是 $f$ 的倍数。对其它参数，03 点源稿 (5) 前的换参数由质量的有界可逆乘子给出，结论随之成立。

## 每个参数的径向表示

另取 $t>0$。按 (4) 写 $f_t=a f$，$a$ 为实函数，因为 (3) 保持实结构，$f_t$ 为 $f$ 的实预解乘子。$a(0)=\sqrt{P/P_t}\,S_t/S>0$，可由 $\langle\Phi,f_t\rangle=S_t/\sqrt{P_t}$ 及 (4) 得到。$a$ 在每个 $[0,c],\ c<b$ 绝对连续，内段有
$$
                   (p a')'=(t-z)p a
$$
的弱等式，因 $(H+t)f_t$ 为零端源。若 $a(r_0)=0$ 于某内点，以其从 $r_0$ 起的尾截断作同一式的型测试。这份截断仍在 (4) 的图内，零端取零，故它的 $H+t$ 平方型为零，于是整段尾为零。$a,p a'$ 满足系数局部可积的一阶系统，在内点唯一延拓即得 $a=0$，与零端矛盾。因此 $a>0$ 于内段，$\mathcal L_{f_t}=\mathcal H_{\rm m}$。

还须证明 $T_t$ 的像占满 $\mathcal H_{\rm m}$ 中 $L_t^{1/2}f_t$ 的正交补，$L_t=H+t$。取单磁子空间的向量 $L_t^{1/2}(v f)$ 垂直于该像，$v$ 在 (4) 的图中。对 $k=V\sigma,\ \sigma\in C_c^\infty(0,b)$，用 $k f_t$ 测试该正交，再减去 $(H+t) f_t$ 与 $\bar k v f$ 的源配对。按 (4) 得
$$
                    \int_0^b(\bar v' a-\bar v a')\,\sigma p\,dr=0 .
$$
故 $v$ 为 $a$ 的倍数。这证明所需的复空间陈述。实结构下 $u_t,v_t$ 的磁坐标都实，且均垂直于 $L_t^{1/2} f_t$，取实部即可回到 (1) 的实投影。所以 $B(t)=0$。

## 尚存的压力

若 (2) 已知，由 (5) 及[归一磁波 (5)](metric.md#一条切线的严格反向界)，$\sqrt t\,\Lambda$ 在 $f_t$ 上的概率于全部 $t$ 不变便足以给该切线的整场伸缩固定。反向也是必要的。若未有 (2)，即使这份概率不变也未排除正余项。t16w [两径向例 (1)](../../20261211-conformal-locality/marginal/spectator.md) 中取 $a_0,b_0>0,\ \delta=a_0+b_0<1/4$，其长度平方压缩为参考值的 $a_0/\delta$ 倍，归一长度概率经伸缩不变。此时 $G=\delta(2-\delta)/12$，故 (5) 的积分项恒零而 $B_{22}=2G b_0/\delta>0$。该全质量实现已由[反向转动](../../20261211-conformal-locality/marginal/rotation.md)排除。这里没有一般性证明 (2)，也没有从单一参数的等号推出伸缩不变。
