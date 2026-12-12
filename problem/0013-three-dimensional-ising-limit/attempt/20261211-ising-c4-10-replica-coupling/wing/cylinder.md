# 横向无截断的未来区域与远端读数

ising-max-10，Lacia。三维最近邻、单位耦合、精确临界、零场、无限体积自由态的任一实际磁切线。下文在同一切线的内核网中用 t16x [楔与菱形 (1)、(4)–(5)](../../20261211-ising-kac-fold/modular/wedge.md)（blob b5f69893）、08 [横向聚类](../../20261211-ising-c4-08-even-spectrum/charge/cluster.md#固定环的分解)（d5e7e401）、07 [切线之间的强收敛](../../20261211-ising-c4-07-radial-comparison/cone/flip.md#磁切线之间的强收敛)及该稿末段的 Poincaré 强收敛（5d9ed4ef）。包括上游在内按候选采用。

## 圆柱方向

令 $u=t-x,\ v=t+x$，线元 $du\,dv-dy^2$。有
$$
       G=\{u,v>0\},\qquad
       \boxed{\quad \mathcal M(G)=B(\mathcal H).\quad}                \tag{1}
$$
这里 $y$ 没有限制。取任一有界局部元 $B$，记 $B(t,y)$ 为其时间及横向平移。若 $C$ 与 $\mathcal M(G)$ 对易，则
$$
     F(t,y)=\omega(C B(t,y))-\omega(B(t,y) C)
$$
在全部充分大 $t$ 上为零，起点与 $y$ 无关。用横向 Schwartz 函数积分，其 Fourier 支撑在 $|k_y|>\epsilon$。由前向谱，两项关于时间分别是支在 $[\epsilon,\infty)$ 和 $(-\infty,-\epsilon]$ 的有限复测度的 Fourier 变换，约定正号指数。差亦然，但有频率隙并只在时间的左半线可能非零，所以恒为零。

说明最后一步。平移起点为零，设差为 $\int e^{iEt}d\nu(E)$，对 $t>0$ 为零。在正半线乘 $e^{-izt}$ 积分，$\operatorname{Im}z<0$，得 $\int(E-z)^{-1}d\nu(E)=0$。穿过频率隙解析延拓到上半面，两岸差给 $\nu=0$。由正负支撑互斥，两项各自为零。这对所有上述横向窗成立，故未作窗的每项关于横动量只支在零。横向聚类使该投影仅为真空，于是 $\omega(CB)=\omega(C)\omega(B)$。对一枚小菱形的全部 $B$ 应用，得 $C^*\Omega=\overline{\omega(C)}\Omega$。因 $\Omega$ 对 $\mathcal M(G)$ 循环，证毕。

## 远端的统一消失

设 $D^\pm$ 为以 $(u,v,y)=(2,2,\pm4)$ 为心、在静止系半径小于 $1/10$ 的固定小开菱形。以
$$
        L_{p,q}(u,v,y)=(e^pu,e^qv,e^{(p+q)/2}y)
$$
表示一次推进及换单位。令 $\mathcal T_N$ 为任意多个 $L_{p,q} D^\pm$ 上的联合代数，要求每一项 $\max(p,q)\ge N$，另一坐标可任意负。则对于固定菱形内随切线强星连续的任一有界读数 $A_X$，
$$
 \boxed{\quad \sup_X\sup_{C\in\mathcal T_N,\ \|C\|\le1}
       |\omega_X(A_X C)-\omega_X(A_X)\omega_X(C)|\longrightarrow0 .\quad}
                                                                     \tag{2}
$$
也可允许该族沿任意切线收敛列再抽到强星收敛。这里的代数和态按 $X$ 取。只需固定大小的实时间平移后的有界连续面柱，正好有给定连续性。

确实对固定紧集 $K\subset G$、$w\in K$ 及 $z\in L_{p,q}D^\pm$，令 $r=e^{(p+q)/2}$，则
$$
       (w-z)^2\le C_K+C_Kr-c r^2-c_K(e^p+e^q)
                         \ \longrightarrow-\infty .                \tag{3}
$$
用到 $z^2\le-c r^2$，两项交叉贡献 $-u_wv_z-v_wu_z$ 都为负。于是对所有足够大的 $N$，$C$ 与任一固定内菱形 $Q\Subset G$ 的局部元对易。

若 (2) 不成立，取反设列，先抽到切线收敛。在 07 的变化 Hilbert 空间中按可数稠密表对 $C$ 抽弱算子极限。固定局部生成元及其伴随有强逼近，所以极限算子同每个 $\mathcal M(Q)$ 对易。这里只需静止朝向的菱形，先取同一时刻的面乘法及重采样，再作固定时间平移，已足以在 (1) 的证明中应用。由 (1) 极限必为标量，与 $A_X^*\Omega_X$ 强收敛矛盾。证明并未应用远端生成元数目的上界。

对 $V_+=\{u,v>0,\ uv>y^2\}$，上述证明的时间起点依赖 $y$，横向频率隙不能这样取出。没有断言 $\mathcal M(V_+)=B(\mathcal H)$，也未得到整未来锥的标准性。
