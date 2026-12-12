# 由细动量管在固定纤维产生局域零质量导数波

采用[零质量壳](shell.md)、[虚时紧性](compact.md) 和 c4-08 [伸缩搬运 (1)–(2)][net]。写 $\sigma_{\log L}X$ 为在切线 $X$ 中用长度 $L$ 作一单位并重定标后的场律。设 $\pi_*$ 是切线紧集上的任一伸缩不变概率。若 $P_{0,X}\ne0$ 的集合有正概率，则有一枚固定切线 $Y$、一枚单位空间方向 $\omega_*$、一个整数 $m\ge0$ 和一枚非零实重数向量 $a\in\mathcal K_{Y,\mathbb R}$，使
$$
       (i q_+)^m\widehat f(q)a\in V_Y(O)
            \quad(f\in C_c^\infty(O;\mathbb R)),\qquad
            q_+=\frac{q^0+\mathbf q\cdot\omega_*}{2}.              \tag{1}
$$
左端按 $Y$ 中的 (1) 标量壳嵌回整份物理空间，$O$ 可以是任意开区。结论没有对单个 $X$ 作自伸缩假设。证明分为两种长度变化，先把时间样谱分离，再取射线上的首个非零 Taylor 系数。

## 选择源向量

反设上述正概率情形。按[壳稿末节](shell.md)，可在正概率集选同一可数表中的实偶中心化向量 $z_X\in V_X(Q_R)$，$\|z_X\|\le1$，角谐固定，$P_{0,X}z_X\ne0$。可用偶柱余弦减均值后整体除以二，再对旋转作实三角平均。固定 $R$ 可取足够大整数。其 $P_0$ 投影波记为 $\psi_X$。由[壳稿 (3)–(4)](shell.md) 可再选一个固定正概率集 $B$，使得
$$
      m_X=m,\qquad \|a_{m,X}(\omega_*)\|\ge c>0                      \tag{2}
$$
在其上成立，$m_X$ 是所有角向同时计算的最小消失阶。取可数稠密方向和有理 $c$ 即够。可测性只需物理平移谱在固定向量上的矩阵元，用 [net][net] 的共同可数表、能量与空间平移的有界谱演算及 (4) 的极限。以下外推到任意一枚源 $X\in B$ 时都可以独立选择其标量重数表示。

## 伸缩及推进

记 $p_\pm=(p^0\pm\mathbf p\cdot\omega_*)/2$，$p_\perp$ 为横向空间坐标。因而 $p=p_+ n_++p_- n_-+p_\perp e$，$n_\pm=(1,\pm\omega_*)$，$e$ 为横向单位空间向量。取 $0<\epsilon<1,\ L\epsilon>1$，取推进 $\Lambda$ 令零坐标乘子依次为 $(L\epsilon)^{-1}, L\epsilon$。令 $Y=\sigma_{\log L}X$。将源态从 $X$ 搬到 $Y$，再作用该推进，记合成酉为 $S_{X,L,\epsilon}$。具体搬运是 [net (1)][net] 中 $V_L$ 对应的纤维酉的**逆**。它把源区 $Q_R$ 送入 $\Lambda Q_R/L\subset Q_{C R\epsilon}$。平移交织为
$$
    S U_X(x) S^{-1}=U_Y(\Lambda x/L),\qquad
    q=L\Lambda p,\quad
    q_+=p_+/\epsilon,\quad q_-=L^2\epsilon p_-,
              \quad q_\perp=Lp_\perp .                             \tag{3}
$$
确实 $q\cdot\Lambda x/L=p\cdot x$。局域代数的搬运可以直接在平面迹乘法、局部更新及磁网楔交上核对，见 [增广实空间 (1)][aug]。在零壳上 $S$ 送 $\psi_X$ 到
$$
        L^{-1/2} W_{X,L}\psi_X(\Lambda^{-1}q/L)
$$
其中 $W_{X,L}$ 是实重数酉。因壳测度在伸缩下为一次，搬运去掉动量换元和该因子后交织连通 Poincaré 群，按[壳稿](shell.md) 的乘子论证只在重数上作用。伸缩搬运还交织标准楔共轭，故保持实结构。推进本身不作用在重数上。

对任意实紧支光滑 $f$，设
$$
     Z_{X,L,\epsilon}(f)
       =\sqrt L\,\epsilon^{-m}\widehat f(P_Y)\, S_{X,L,\epsilon} z_X ,
                                                                         \tag{4}
$$
这里 $P_Y$ 指三维平移动量。乘子为实系数的平移积分。故若 $\operatorname{supp}f+Q_{2CR\epsilon}\subset O$，此向量就在 $V_Y(O)$，不对 (4) 预先作谱截断。

## 时间样污染趋零

取固定充分大 $N$，如 $N>m+10$。令
$$
    d_{X,L,\epsilon}=
      L\epsilon^{-2m}\int_{\{M>0\}}
            (1+(L\Lambda p)^0)^{-N}d\nu_{z_X}(p).
$$
(4) 的正质量部分范数平方至多 $C_f d_{X,L,\epsilon}$，且对每个固定 $X,\epsilon$，
$$
                        \lim_{L\to\infty}d_{X,L,\epsilon}=0 .       \tag{5}
$$
由[壳稿 (5)](shell.md) 只须看被积式的空间旋转平均。设 $\theta\in[-\pi,\pi]$ 为 $\mathbf p$ 与 $\omega_*$ 的夹角。无论 $|\mathbf p|/E\in[0,1]$ 取何值，均有 $p_-\ge c E\theta^2$，因为余弦非负时用 $1-\cos\theta$，其余用 $1$。故
$$
    L\int_{-\pi}^{\pi}(1+q^0)^{-N}d\theta
        \le L\int_{\mathbb R}(1+cL^2\epsilon E\theta^2)^{-N}d\theta
        \le C(\epsilon E)^{-1/2}.
$$
固定 $M>0$ 时 $p_-\ge(E-|\mathbf p|)/2>0$，故上式左端趋零。由[壳稿 (6)](shell.md) 用支配收敛，得 (5)。这里没有用到壳附近质量测度有密度。

## 零质量部分

固定 $\epsilon$，先送 $L\to\infty$。零壳上 (4) 的波为
$$
        \epsilon^{-m}\widehat f(q) W_{X,L}\psi_X(p_L(q)),\qquad
        p_L(q)=\epsilon q_+ n_+
             +(L^2\epsilon)^{-1}q_- n_-+L^{-1}q_\perp e .
$$
以 $\epsilon q_+ n_+$ 代替 $p_L(q)$ 在壳范数中的误差趋零，**对源 $X\in B$ 一致**。由[壳稿 (2)–(3)](shell.md)，实动量上 $\widehat g,\widehat h$ 连同一阶导数有固定多项式上盖，$|\mathbf p|$ 为 Lipschitz，故误差至多 $C_f \epsilon^{-m}(L^{-1}+(L^2\epsilon)^{-1})$。再用最小消失阶 $m$ 的 Taylor 式，得
$$
 \left\|P_{0,Y}Z_{X,L,\epsilon}(f)
       -(i q_+)^m\widehat f(q) W_{X,L}a_{m,X}(\omega_*)\right\|
    \le C_f\left[\epsilon+
           \epsilon^{-m}\big(L^{-1}+(L^2\epsilon)^{-1}\big)\right]. \tag{6}
$$
常数仅需 $f$ 的固定 Schwartz 半范数，因 $q^0=|\mathbf q|$ 且 $\mu$ 在零处局部有限。这里 $\psi_X$ 的重数基可逐个选择，误差界不依赖该选择。

## 在同一目标纤维取极限

取 $\epsilon_j=2^{-j}$，按 (5) 及概率的支配收敛，对每个 $j$ 取足够大的 $L_j$ 使 (6) 右端括号小于 $2\epsilon_j$，且
$$
          B_j=B\cap\{X:d_{X,L_j,\epsilon_j}\le\epsilon_j\},
               \qquad \pi_*(B_j)\ge\pi_*(B)/2 .
$$
可取 $L_j$ 为二的整数幂，故只需离散伸缩不变性。由不变性，
$$
        \pi_*\big(\limsup_j\sigma_{\log L_j}B_j\big)
                           \ge\pi_*(B)/2 .
$$
取其中一枚 $Y$，沿所给无穷子列令 $X_j=\sigma_{-\log L_j}Y$，于是源均在 $B_j$。记 $a_j=W_{X_j,L_j} a_{m,X_j}(\omega_*)$。由 (2) 和统一上盖，$0<c\le\|a_j\|\le C$。对每个固定 $f$，(4) 与 $(i q_+)^m\widehat f(q)a_j$ 的范数差趋零。若只取可数共同满测条件，选择 $Y$ 时排去相应零测集即可。

固定一枚积分非零的实测试 $f_0$。相应 (4) 在同一个 $V_Y(Q_{R'})$ 中有界，故由[虚时紧性 (1)](compact.md) 在作用 $e^{-D_Y}$ 后有强收敛子列。另一方面
$$
  \left\|e^{-D_Y}(iq_+)^m\widehat f_0(q)(a_j-a_k)\right\|
      =\left(\int_{\mathcal C_+}e^{-2q^0}q_+^{2m}
                  |\widehat f_0(q)|^2 d\mu(q)\right)^{1/2}
                                    \|a_j-a_k\| .
$$
系数有限且严格正。因此同一子列有 $a_j\to a\ne0$。对任意给定 $f$，(4) **未经虚时作用**也沿此子列收敛到 (1) 左侧。若 $f$ 紧支于 $O$，最终 (4) 在 $V_Y(O)$，用闭性完成 (1)。整个步骤没有假定各切线之间存在统一的实空间紧算子，也未要求粒子重数有限。

[net]: ../../20261211-ising-c4-08-even-spectrum/net.md
[aug]: ../../20261211-ising-c4-08-even-spectrum/ward/algebra.md
