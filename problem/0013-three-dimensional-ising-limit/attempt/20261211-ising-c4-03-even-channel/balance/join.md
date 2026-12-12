# 真实磁点的副本配对与统一下逼近

本端 ising-03，Lacia。2026-12-12 UTC。沿用[实时磁点与截锥 (1)–(6)](point.md)及其候选输入。固定题定模型的任意实际切线，在同一内菱形增广网取 $C_T=V_+\cap\{u<T\}$，$2\le T<\infty$。$T=\infty$ 指整个未来锥。用 $x_\epsilon=X(f_\epsilon)\Omega$ 表实光滑非负近似单位在 $e_0$ 的磁波，$f_\epsilon$ 的支撑缩至 $e_0$。取
$$
      z_T(X)=\lim_{\epsilon\downarrow0}
                      \|\Delta_T^{1/4} E_T x_\epsilon\|^2,
$$
有限 $T$ 时 $E_T=1$，$E_\infty=E$ 为标准部分。即 $z_T=Z_X(\sqrt{T-1})$，$z_\infty=Z_X(\infty)$。由单点稿，全部 $X$ 的 $z_\infty(X)\ge K_X(2)$ 足以推出完整 Comparator C。

## 统一的非负层

写 $H_T$ 为区域的实闭空间，$P_T$ 为到它的实正交投影，$H_T'=(iH_T)^{\perp_{\mathbb R}}$ 是辛正交补，$P_T'$ 为到 $H_T'$ 的实正交投影。设
$$
         B_T=-P_T i\big|_{H_T},\qquad
         a_j=4^{-j}\binom{2j}j .
$$
$B_T$ 是实反对称收缩，由虚内积决定，
$\Re\langle v,B_T w\rangle=\Im\langle v,w\rangle$。有非负下逼近
$$
 \boxed{\begin{gathered}
       s_j(T,X)=\lim_{\epsilon\downarrow0}
                     \|P_T' B_T^j x_\epsilon\|^2,\qquad j\ge0 ,\\
       0\le z_T(X)-\sum_{j=0}^{N-1}a_j s_j(T,X)
                    \le C\, N^{-1/2}\log^{2\beta}(2+N),
                       \qquad N\ge1,\qquad \beta=1/2+\delta_+<3/4.
 \end{gathered}}                                                     \tag{1}
$$
上盖与切线及 $2\le T\le\infty$ 无关。各层向量自身也有强极限。$j=0$ 一层只取实点波的对易侧最大实相关。其余层再取指定次的虚内积投影。尤其无需以 $x_\epsilon$ 发散的普通范数支付尾项。

## 有限 Gram 与两个副本

先取有限 $T$。对任意 $x\in H_T$，选一个包含 $x$ 的有限维实空间 $U\subset H_T$，取一组实基 $h_1,\ldots,h_l$ 并写 $x=\sum t_j h_j$。令 $G=(\langle h_i,h_j\rangle)_{ij}$，内积第二槽线性。则
$$
 \boxed{\quad
       \|\Delta_T^{1/4}x\|^2
        =\inf_{U\ni x}\ \max_{C}
             t^\top C t,\qquad
       C=C^\top\text{ 实},\qquad
         \begin{pmatrix} G&C\\ C&\bar G\end{pmatrix}\succeq0 .
       \quad}                                                       \tag{2}
$$
可取区域自伴算子作用在真空所得向量的一份稠密表及 $x$ 构成有向族，取上面下确界。$x=0$ 时直接读零。对单个 $U$，最优 $C$ 为正矩阵的几何平均
$$
        G\#\bar G=G^{1/2}(G^{-1/2}\bar G G^{-1/2})^{1/2}G^{1/2}.
$$
也可只作实运算，设 $S=\Re G$，$R=S^{-1/2}(\Im G)S^{-1/2}$，则最优值矩阵是
$S^{1/2}(1+R^2)^{1/2}S^{1/2}$。

证明。因 $H_T$ 标准，实独立推出复独立，故 $G>0$。分块正性给 $CG^{-1}C\le\bar G$，施以合同、取平方根，得到 $C\le G\#\bar G$。在 $S$ 归一后的实基中，两套 Gram 为 $1\pm iR$，它们对易，故几何平均就是 $(1+R^2)^{1/2}$，实对称且达到上盖。几何平均按合同变换，亦可直接从正解方程 $CG^{-1}C=\bar G$ 的唯一性得到。

令 $V:\mathbb C^l\to\mathcal H$ 以 $h_j$ 为列。Tomita 实关系给 $(\Delta_T^{1/2}V)^*\Delta_T^{1/2}V=\bar G$，故把 $\Delta_T$ 的型限制到 $U+iU$，在此复子空间上取正算子 $\Delta_U$，有
$$
           V^*\Delta_U^{1/2}V=G\#\bar G .
$$
这是因为 $VG^{-1/2}$ 等距。对正自伴算子 $D$，
$$
       \langle x,D^{1/2}x\rangle
          =\frac1\pi\int_0^\infty t^{-1/2}
               \inf_{y\in\operatorname{Dom}\sqrt D}
                  \{\|x-y\|^2+t^{-1}\|\sqrt D\,y\|^2\}\,dt ,
$$
谱上最小值系数为 $\lambda/(\lambda+t)$。所以有限空间的这些值随空间增大不增。实稠密表复化后是 Tomita 图的核，因为实槽 $h,k$ 对应两个图槽 $h+ik,h-ik$，故内部最小值递减到全图值。可沿稠密序列取极限，以初始有限空间的可积量支配。由此得 (2)。

若构造两份真空边缘相同的相互对易代数副本，在第二份用反线性复制，则任意自伴表 $A_i$ 的两套真空向量 Gram 为 $G,\bar G$。两份的交叉矩阵为实数，因为两代数对易。可将其转置取平均，分块正性由取共轭再换两槽保持，且实向量的对角配对不变。因此任意此类完整副本配对都给 (2) 的**下界**。规范的一份是原代数与 $J_T A_i J_T$，对角恰为 $\langle x,J_T x\rangle=\|\Delta_T^{1/4}x\|^2$。对一般实闭空间向量，只须两份保持 Gram 且交叉实的向量表，无须另行构造代数。反过来，(2) 允许每张有限表单独选 $C$，不要求优化矩阵源自同一份全局副本。

## 投影的谱式

先在标准部分令 $D_T=-\log\Delta_T/(2\pi)$，$A=\tanh(\pi D_T)=(1-\Delta_T)/(1+\Delta_T)$。实向量 $h$ 满足
$$
            P_T i h = i A h .
$$
确实 $iAh$ 属实空间，因为 $J_T A J_T=-A$，$i(1-A)h$ 属于 $iH_T'$，因 $1-A=2\Delta_T/(1+\Delta_T)$，代入 $J_T\Delta_T^{-1/2}$ 即得不动性。若有非标准的复直和项，$B_T$ 在该项就是 $-i$，而 $P_T'$ 消去该项。对 $h\in H_T$，记 $g=\Delta_T^{1/4}E_T h$，它满足 $J_Tg=g$，故 $D_T$ 的谱测度 $\gamma_g$ 关于零对称。于是
$$
 \begin{aligned}
      \|P_T' B_T^j h\|^2
         &=\|B_T^j h\|^2-\|B_T^{j+1}h\|^2\\
         &=\int_\mathbb R \operatorname{sech}(\pi t)
                             \tanh^{2j}(\pi t)\,d\gamma_g(t).
 \end{aligned}                                                       \tag{3}
$$
末步先将 $(1-A^2)A^{2j}$ 配在 $E_T h$ 上，换成 $g$ 时多出 $e^{\pi t}$，对称化后得所示核。第一式也表明复直和项不贡献。由 (3) 对两枚点窗的差使用，单点稿的模中点强极限即给各层向量强收敛。

用 $\sum a_j r^j=(1-r)^{-1/2}$，(3) 经正积分给 (1) 的级数。取 $r=\tanh^2(\pi t)$，有
$$
          \sqrt{1-r}\sum_{j\ge N}a_j r^j\le r^N
                     \le\exp(-N\operatorname{sech}^2(\pi t)),
$$
第一步因 $a_j$ 不增。取 $0<\theta\le\pi/4$，$\lambda=1/2-\theta/\pi$，右侧至多
$C N^{-\lambda}e^{(\pi-2\theta)|t|}$，常数可统一。对称性给
$$
    \int e^{(\pi-2\theta)|t|}d\gamma_g(t)
            \le 2\|\Delta_T^{\theta/(2\pi)}E_T h\|^2 .
                                                                    \tag{4}
$$
对支在 $C_2$ 的实点窗，(4) 右侧以 $T=2$ 的值为上盖。由图第一块的序即可，如[单点稿 (5) 后](point.md#热积分和两个极限次序)，在正则化的逆上取 $\theta/\pi$ 次幂，算子单调性由正预解积分给出。在无穷端对非标准部分取零。

## 小角度的统一上界

下面证明对所有充分小的实点窗
$$
          \|\Delta_2^{\theta/(2\pi)} x_\epsilon\|^2
                       \le C(\sin\theta)^{-2\beta},
                  \qquad 0<\theta\le\pi/4 .                          \tag{5}
$$
按单点稿的坐标 $s=2$，把点移到 $(-1,1,0)$ 周围，写小邻域中 $p=(-U,V,y)$，$9/10\le U,V\le11/10$，$|y|\le1/10$。记 $\eta=\sin\theta,\ \gamma=\eta+i\cos\theta$。实窗推进向上移 $\theta$ 时，与单点稿 (3) 同理，先把有界相位乘在已知图向量上，再反读无界指数。模幂后的范数即用楔推进高 $\theta$ 后再乘 $e^{\eta Q/2}$ 的范数。每个点的横 Fourier 波除去无关酉后可写成
$$
       \sqrt{\frac{2b}{U\gamma}}\,
       e^{i e^{i\theta}b V-b(Y-y)^2/(U\gamma)+\eta bY^2/2}
                      e^{\eta b\kappa/2} G_{U\gamma/(4b)} .
$$
其横向平方积分的标量因子至多 $C\sqrt{b/\eta}\,e^{-c b\eta}$，因为 $\Re(1/\gamma)=\eta$，而 $V-y^2/(2-U)$ 有正常数下界。内部向量满足
$$
    \|e^{\eta b\kappa/2}G_{U\gamma/(4b)}\|
             \le C\sum_{\delta=\delta_-,\delta_+}
                               (b/\eta)^{\delta/2}.                \tag{6}
$$

核实 (6) 时须保留复 Gaussian 的二次振荡。对质量窗的整轴 Fourier 变换，置 $q=\sqrt{b\eta}\,\ell$，$\ell$ 是质量 Fourier 时间。在 $|q|$ 轴用固定单位间隔的光滑分割，按偶函数合并正负片，片号为 $n\ge0$。每片逆变换是有限个形如
$$
      c_{U,\theta}\eta^{-1/2}
       \int \chi_n(q)e^{-q^2/U}
         \exp\left(\frac i\eta
                  \left(\frac{\cos\theta}{U}q^2+\zeta q\right)\right)dq,
              \qquad \zeta=m\sqrt{\eta/b},
$$
的积分，$|c_{U,\theta}|\le C$，$\chi_n$ 支于 $||q|-n|\le1$。当 $|\zeta|\le C_0(n+1)$ 时，用二次相位估计，积分模至多
$C\sqrt\eta(\|\chi_n e^{-q^2/U}\|_\infty+\|(\chi_n e^{-q^2/U})'\|_1)$。这可围绕唯一驻点分出宽 $\sqrt\eta$ 的小段，其余部分对一次相位导数分部。$\cos\theta\ge1/\sqrt2$ 给统一常数。当 $|\zeta|>C_0(n+1)$ 时，取充分大的 $C_0$，按相位导数反复分部，任取 $k\ge1$ 得 $C_k(\eta/|\zeta|)^k$ 乘振幅前 $k$ 阶导数的一次范数和。合并后每片逆变换的模至多
$$
             C_k(1+n)^{C_k}e^{-(n-1)_+^2/U}
                                   (1+m\sqrt{\eta/b})^{-k}.
$$
由[磁质量与支撑 (1)–(2)](../../20261211-conformal-locality/light/scalar.md)，取 $k$ 足够大时，该片的普通范数有 (6) 的质量因子，长度支撑至多 $(n+1)/\sqrt{b\eta}$，故加指数至多付 $e^{(n+1)^2/2}$。因 $1/U>1/2$ 有固定余量，各片可求和，得 (6)。与横向上盖相乘后按 $db/b$ 积分，结果至多
$$
         C\sum_{\delta=\delta_-,\delta_+}\eta^{-1-2\delta} .
$$
点窗按非负单位质量平均，三角不等式即得 (5)。点到紧窗的图逼近可先对固定的 $\eta$ 取有界 $Q$ 谱截断再放开，如单点稿的同一闭图证明。

对 (3) 的余项用 (4)–(5)，取 $\theta=\min(\pi/4,1/\log(2+N))$，再令 $\epsilon\to0$，得到 (1)。

**未证处。** (1) 和 (2) 是逐个测试的下逼近和副本变分式，未给出达到 $K_X(2)$ 的实际副本构造。版本为 2026-12-12 09:14 UTC 单点稿 SHA256 前缀 33d1f0015da2，磁质量与支撑 Git blob 5064b92927dc。
