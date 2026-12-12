# 半空间条件响应的局部重权极限

**条件证明，ising-c4-05。** 本页直接复用 ising-c4-03 在 `304d91c` 的[重权平面混合 (1)](../../20261211-ising-c4-03-even-channel/mixing.md)、[有号端点因子的局部化 (2)、(6)–(7)](../../20261211-ising-c4-03-even-channel/annealed.md)。[本目录的对数混差 (1)](distortion.md) 另允许同时改变远处递增读数，并对任意实场成立。此处 $\pi$ 为真实整面 $\eta$ 的律。取 $u=(0,0,1)$，$X_N=\sigma_{z_N}/g_N$，令
$$
  W_N(\eta)=\Gamma_\eta(\sigma_u,X_N),\qquad
  d\pi_{q,N}=\frac{W_N^q}{E_\pi W_N^q}\,d\pi .
$$
对每个固定实数 $q$，存在整面概率 $\omega_q$，并有 $C,\epsilon>0$ 使对只读水平 $Q_r$ 的任意非负 $H$，
$$
 \boxed{\qquad E_{\pi_{q,N}}H
     = E_{\omega_q} H\,[1+O((r/N)^\epsilon)]\qquad(N\ge Cr).\qquad} \tag{1}
$$
常数可在有界 $q$ 区间统一。该概率来自原格根固定、外端送远，$r/N\to0$。这还没有证明在 $r\asymp N$ 的读数上跨缩放收敛。

## 终点选择

更一般地，将 $W_N^q$ 换成
$$
                Y=\prod_i G_{F_i}(\eta)^{q_i},\quad
         \sum_i q_i=q,\qquad \sum_i|q_i|\le C_1
$$
的有限乘积。$G_{F_i}(\eta)=\Gamma_\eta(\sigma_u,F_i)$，各 $F_i$ 为给定底面前已固定、在开半空间中支撑于 $Q_N$ 之外的有限递增非常数函数。也可取[侧顶振幅](distortion.md) $a_u^\eta(M_i)$，$M_i\ge N$。该权归一后对 (1) 相同，常数允许依赖 $C_1$。各权对给定有限端点都严格为正，有限能和场图样紧性给按端点允许依赖的上下界。

在 $\pi_{q,N}$ 中再倾斜 $Y/W_N^q$。由[对数混差 (1)](distortion.md)，将半径 $v\asymp \sqrt{rN}$ 内的底面图样全部替为固定图样，商的相对误差为 $O((v/N)^\delta)$。这是因为对数商可分解成 $q_i$ 倍的各个 $\log(G_{F_i}/W_N)$。替换后的商只读 $Q_v$ 外图样。[重权平面混合 (1)](../../20261211-ising-c4-03-even-channel/mixing.md) 的 $r$ 取一，内端半径取本页 $r$ 的大固定倍，外端取 $v$，因而与 $H$ 的联合均值有相对 $O((r/v)^{\epsilon_q})$ 误差。商分别在分子和分母替回，即证
$$
        E_\pi[HY]/E_\pi Y
         = E_{\pi_{q,N}}H \,[1+O((r/N)^\epsilon)] .
$$
支持距恰为 $N$ 时可把界中的 $N$ 换为其一半。取 $Y=W_M^q$，$M\ge N$，每个固定图样的概率满足相对 Cauchy 条件，极限仍严格为正。有限表相容给 $\omega_q$，并证明 (1)。令 $N\to\infty$ 还得 $\omega_q$ 本身有同一内外相对混合幂，先取有限柱事件再用单调类。

特别地，$\omega_0=\pi$，$\omega_1$ 在局部底面函数上的值可由 t13s 的[镜奇磁偶极 (1)](../../20261211-tangent-uniqueness/defect/mirror-rank.md)读取。事实上
$$
 E_\pi[H W_N]
   =g_N^{-1}E[H(\eta)(\sigma_u-\sigma_{-u})\sigma_{z_N}],
$$
由上下半空间给定零层后的条件独立及反射。取 $H=1$ 即得分母。一般 $H$ 可先取全翻号偶部。

## 有号读数与局部乘子

对任意 $H$ 只读水平 $Q_r$，$F,G$ 读 $Q_d$ 外开半空间有限记录，$\|F\|_\infty,\|G\|_\infty\le1$，$d\ge C r$，有
$$
 \begin{split}
 &\left| E_\pi\big[(H-E_{\omega_2}H)
          \Gamma_\eta(\sigma_u,F)\Gamma_\eta(\sigma_u,G)\big]\right|\\
 &\hspace{25mm}\le C\|H\|_\infty d^{-3}(r/d)^\epsilon .
 \end{split}                                                       \tag{2}
$$
不要求 $F,G$ 递增。取 $N\asymp d$ 为足够小的固定倍。写
$$
        J_F=\Gamma_\eta(\sigma_u,F)/W_N .
$$
按[有号端点 (2)、(6)–(7)](../../20261211-ising-c4-03-even-channel/annealed.md) 中的 $N(G)$ 公式，$J_F,J_G$ 一致有界，且更改 $Q_{v}$ 内的底面图样仅有 $O((v/N)^{\epsilon_0})$ 绝对误差，$v\asymp\sqrt{rN}$。明确取该稿中 $T\asymp N(v/N)^\theta$，$\theta>0$ 小，先在 (5) 中把近端改至 $z_T$，再用 (7) 末行，误差为
$$
           C\{(T/N)^\eta+(v/T)^\lambda (N/T)^D\}.
$$
因 $T\gg v$，参数可统一选好。此处不改读数本身。将 $J_FJ_G$ 在内图样固定后与 $H$ 用同一重权混合，$E_{\pi_{2,N}}H$ 再由 (1) 换成 $E_{\omega_2}H$。最后 $E_\pi W_N^2\asymp N^{-3}$，由[平方稿 (1)](../second.md)，即得 (2)。
