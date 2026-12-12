# 以奇异端点构造标记桥

采用[能量迹 (1)–(4)](trace.md)及其条件。沿用 $E,\mu,q,\mathscr H,\mathscr V,S_t,\mathcal T$。以下只构造任意有限个时刻的相容律。上、下端在各自的 $q$ 上指定，任一严格内点用 $\mu$。内点即使无限靠近端点也不改用 $q$。

## 任意时刻的律

给定非负有界函数 $a,b$，位置紧支。用 $a q,b q$ 作两端，$T>0$，总质量
$$
       m_T(a,b)=\langle a q,S_T(b q)\rangle .
$$
非负性来自迹、半群均保正。把
$$
    u_s^a=S_s(a q),\qquad u_s^b=S_s(b q),\qquad s>0
$$
视为 $\mathscr H$ 中的非负函数。对 $0<t_1<\dots<t_j<T$，给实有界 Borel 读数 $H_i$，有一份有限正测度使
$$
 \boxed{\begin{aligned}
 &\mathcal B_T^{a,b}\left[H_0(Z_0)
             \left(\prod_{i=1}^j H_i(Z_{t_i})\right) H_{j+1}(Z_T)\right]\\
 &\quad=\left\langle u_{t_1}^{aH_0},
                  H_1 S_{t_2-t_1}\cdots H_{j-1}S_{t_j-t_{j-1}}
                              H_j u_{T-t_j}^{bH_{j+1}}\right\rangle_{\mathscr H}.
 \end{aligned}}                                                     \tag{1}
$$
右侧 $H_i$ 为乘子，$j=1$ 时中段只有 $H_1$。写 $Z_t=(\Xi_t,Y_t)$。时间反向交换 $a,b$，总量 $m_T(a,b)>0$ 时归一得到概率桥，期望写作 $\mathbb E_T^{a,b}$。任意有限个时刻下，给定 $Z_t$ 后过去与未来独立。对 $0<t<T$，
$$
 \boxed{\begin{aligned}
    \mathcal B_T^{a,b}(Z_t\in dz)
          &= u_t^a(z)u_{T-t}^b(z)\,\mu(dz),\\
    R_t &=\mathbb E_T^{a,b}[H_0(Z_0)\mid Z_t,Z_{t'},\ldots,Z_T]
                  =\frac{u_t^{aH_0}(Z_t)}{u_t^a(Z_t)},
                      \qquad t<t'<\dots<T .
 \end{aligned}}                                                      \tag{2}
$$
零分母处任取有界值。只给 $Z_t$ 时也成立。$R_0=H_0(Z_0)$，且
$$
      R_T=\frac{\mathcal T u_T^{aH_0}(Z_T)}
                      {\mathcal T u_T^a(Z_T)} .
$$
因此任一实凸函数 $\Phi$ 在 $[-\|H_0\|_\infty,\|H_0\|_\infty]$ 有限时，$\mathbb E_T^{a,b}\Phi(R_t)$ 随 $t$ 非增，$t_1<t_2$ 时二次损失为 $\mathbb E_T^{a,b}|R_{t_1}-R_{t_2}|^2$，这里用了 $\Phi(r)=r^2$。所有读数允许依赖**完整**面记录。

## 构造和迹的取法

$S_t$ 在 $\mathscr H$ 保正，且 $0\le S_t1\le e^{t\|V\|_\infty}$，见 07 [正传递][transfer]。在标准 Borel 空间上可以取有限测度的转移核。为说明所需条件，只须将第二个变量 Borel 嵌入 $[0,1]$ 中，取有理半线的像，按单调性与从上连续性一次选版本作分布函数。对有界单调列，$L^2(\mu)$ 收敛及正性给几乎处处的单调收敛。所得核在像集外质量的积分为零。这个论证同样可用于
$$
        h\longmapsto \mathcal T S_t h
                       \quad\text{从 }L^\infty(\mu)\text{ 到 }L^1(a q) .
$$
因为 $S_t:\mathscr H\to\mathscr V$ 有界，(1) 的能量迹给相应单调收敛。核总量几乎处处至多 $e^{t\|V\|_\infty}$。将此核乘 $a q$，得到从左端到内点的联合有限测度，内点边际为 $u_t^a\mu$。右端同理，用反向条件核读出 $Z_T$。正时间固定时 $u_t^a,u_t^b$ 事实上有界，因为 $a$ 受光滑紧支非负窗 $f$ 上盖且 $u_t^a\le D P_t\xi(f)=B_t[f]$，后者有固定几何的确定上盖。

以这些核拼接，或以任一内点为根从两侧取条件核，就得到 (1)。右端公式在线性张成的有界乘积上相同，由半群律给相容性，去掉全部内点时在中间任意插一次恒一即可。另由自伴性，$\mathcal B_T^{a,b}$ 的两端边际分别为 $a\,\mathcal T u_T^b\,q$ 和 $b\,\mathcal T u_T^a\,q$。这些等式也核对了所有版本仅需在相应测度下指定。将 (1) 在内点断开，给定该点后确为乘积，再以 $aH_0$ 代 $a$ 即得 (2)。条件期望塔给凸序及二次式。没有假设 $\Xi_t$ 单独是原始真面传递核的样本。

## 全部面矩的正测度表示

$T$ 本身也可积分。对光滑紧支非负窗 $f,g$，有
$$
 \boxed{\quad \int_0^\infty \mathcal B_T^{f,g}[1]\,dT
                      =E_\pi[\xi(f)\xi(g)] .\quad}                  \tag{3}
$$
非零时，先用 $m_T(f,g)\,dT$ 除以右端作时长律，再取该长度的概率桥。时长有限且严格正，密度按 07 [重心式 (1)][point]为
$$
  \frac{m_T(f,g)}{E_\pi[\xi(f)\xi(g)]}
    = \frac{
         \iint f(x)g(z)\,T[-K_X'(R)]/R\,d^2x\,d^2z}
         {\iint f(x)g(z)K_X(|x-z|)\,d^2x\,d^2z},
          \qquad R=\sqrt{T^2+|x-z|^2}.
$$
$K_X$ 是磁二点，区别于算子 $K$。时刻取 $t_i=\lambda_i T$ 时，(1) 的右端对 $T>0$ 连续，由谱演算和有界乘子得到，故按时长积分合法。若 $F=\psi(\xi(f_1),\ldots,\xi(f_n))$，$G=\varphi(\xi(g_1),\ldots,\xi(g_m))$，各窗非负，偏导有界，则
$$
 \boxed{\quad
     \operatorname{Cov}_\pi(F,G)=
           \sum_{i,j}\int_0^\infty
             \mathcal B_T^{f_i,g_j}
              [\psi_i(\Xi_0)\varphi_j(\Xi_T)]\,dT .
 \quad}                                                            \tag{4}
$$
$\psi_i(\Xi_0)$ 指在端点记录的一列 $f$ 窗值取第 $i$ 个偏导，另一端约定相同。等式由[能量迹 (3)](trace.md)拆开两端。多项式也成立，可先单调截断偏导绝对值，按能量迹稿中的非负多项式梯度支配两端，再用 (3) 型谱积分及极限。特别选 $F=\xi(f_1)$，$G=\prod_j\xi(g_j)$，得到将每一份高阶面矩写作余下磁腿在一张**端点记录**上的矩之和，权为相应磁二点。该和式并未断言各项的矩非负。

## 不含记录的标签

在 $f,g$ 桥中只看 $Y_0=x,Y_T=z$。对有界标签 $a_0(x),b_0(z)$，用 07 的重心式及光滑逼近，联合密度正是
$$
 f(x)g(z)\,T[-K_X'(R)]/R .
$$
由 (2) 及 [07 强入口][entry]，给 $Z_t$ 后两端位置条件独立，条件律的密度分别为
$$
      \frac{f(x) B_t^x(Z_t)}{B_t[f](Z_t)},\qquad
      \frac{g(z) B_{T-t}^z(Z_t)}{B_{T-t}[g](Z_t)} .
$$
对右端条件于完整左端记录时用 $\mathcal T B_T^z$，在 $q$ 下按[能量迹](trace.md)末段就是原先的连续位置版本。这个条件分布保留了位置以外的记录，不能直接替换为只在位置空间上的卷积。下页研究两个位置相隔时的[小时间极限](jump.md)。

[transfer]: ../../20261211-ising-c4-07-radial-comparison/shell/transfer.md
[point]: ../../20261211-ising-c4-07-radial-comparison/shell/bridge.md
[entry]: ../../20261211-ising-c4-07-radial-comparison/shell/entrance.md
