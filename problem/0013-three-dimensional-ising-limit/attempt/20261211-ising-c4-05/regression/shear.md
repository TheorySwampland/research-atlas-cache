# 无迹二次权必有非线性部分

**条件推导。** 采用[角向二阶式 (4)–(7)](angular.md)、t13v [真面动量 (1)–(7)](../../20261211-ising-kac-fold/generator/spectrum.md)中的正则动量实解析性、例外动量消去与有号次高斯，以及[二维强源局部极限 (4)](../../20261211-ising-kac-fold/generator/pressure.md)。一致常数另用实际切线族紧性与[分离核导数传递](../../20261211-conformal-locality/stress/kernel.md)。没有预设任何切线有尺度律。

## 一枚非圆二次权

令 $A$ 为实对称二阶矩阵，$A^\circ=A-\operatorname{tr}(A)I/2$。沿用[角向稿](angular.md)的 $R_t^x$，定义
$$
 V_A(f)=\lim_{t\downarrow0}\int f(x)
           R_t^x\big((z-x)^{\mathsf T} A(z-x)\big)\,d^2x,\qquad
 N_A=(1-\Pi)V_A ,
$$
$\Pi$ 是到真面磁线性窗闭张成的正交投影。$V_I=V$。令
$$
 A_1=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad
 A_2=\begin{pmatrix}0&1\\1&0\end{pmatrix},
$$
则 $S_2=V_{A_1}+iV_{A_2}$。以上向量存在于 $L^2$，依 $f$ 在实 Schwartz 空间连续。若 $A^\circ\ne0$，则
$$
 \boxed{\quad
    \|N_A(f)\|_2^2=\int |\widehat f(p)|^2 n_A(p)\,\frac{d^2p}{(2\pi)^2},
    \qquad n_A(p)>0\quad\text{几乎处处}.
 \quad} \tag{1}
$$
这里 $A$ 必须固定，不能任取随动量变化的矩阵。对任意固定非零实 Schwartz 窗 $f$，在 $K(1)=1$ 的实际切线族上，
$$
       \inf_X\ \inf_{\operatorname{tr} A=0,\ \|A\|_{\rm HS}=1}
                     \|N_{A,X}(f)\|_2>0 .
 \tag{2}
$$
若 $f$ 径向，则 $N_I(f),N_{A_1}(f),N_{A_2}(f)$ 两两正交，后两项同范数。因此径向情形 (2) 允许 $A$ 另加任意标量矩阵。结论在有尺度律的切线上照样成立。

## 单个频带通往线性坐标变换

令 $c(p)$ 表真面磁二点谱密度。与[真面动量稿 (1)–(3)](../../20261211-ising-kac-fold/generator/spectrum.md)相同，平移表示在去常数空间谱绝对连续，$N_A$ 平移协变且连续，所以有 (1) 的非负局部可积密度部分，不需要 $n_A$ 径向。由角向稿 (7)，
$$
 \begin{aligned}
 E[V_A(x)\xi(y)]&=-\tfrac12(Ar)\cdot\nabla K(r),\qquad r=y-x,\\
 \Pi V_A(f)&=\xi\!\left(\mathcal F^{-1}(v_A\widehat f)\right),\qquad
 v_A(p)=\tfrac12\big(\operatorname{tr}A+(Ap)\cdot\nabla\log c(p)\big).
 \end{aligned} \tag{3}
$$
Fourier 变换分部时零点的边界项消失，原因为 $|r|^2 K(r)$ 与 $|p|^2 c(p)$ 分别在原点趋零。$v_A$ 有界，避零实解析。

把全部磁窗同时按 $e^{tA}$ 推前，逐边公式中每条边的距离平方的一半导数为 $(x-y)^{\mathsf T}A(x-y)$。所以由[逐槽稿 (3)](../../20261211-ising-kac-fold/generator/velocity.md)相同的求和，
$$
 \sum_i E\!\left[\xi\!\left(\mathcal F^{-1}
      \big(((Ap)\cdot\nabla+v_A)\widehat f_i\big)\right)
                  \prod_{j\ne i}\xi(f_j)\right]
        =-\sum_i E\!\left[N_A(f_i)\prod_{j\ne i}\xi(f_j)\right].
 \tag{4}
$$
角向稿 (7) 只写了双点版本，(4) 中的多点版本直接将[单环 (3)](../../20261211-ising-kac-fold/generator/annulus.md)对所有环相加。权的绝对值受 $\|A\||x-y|^2$ 控制，碰撞带由逐边 Wick 上盖去掉。

设 $n_A$ 在某个正面积集上为零。实性保证密度偶，可取该集合的一个有界对称正面积子集 $E$，离零有正距。对 $m$ 点约化谱 $S^{(m)}$，在总动量为零且任何非空真子集的动量和不为零的正则区，(4) 的左侧有实解析密度
$$
     \left[\sum_{i=1}^m v_A(p_i)-(m-1)\operatorname{tr}A
                   -\sum_{i<m}(Ap_i)\cdot\nabla_{p_i}\right]S^{(m)} .
 \tag{5}
$$
这是总动量超平面上的分部积分。按[真面动量稿 (6)–(7)](../../20261211-ising-kac-fold/generator/spectrum.md)，在正则区的乘积小盒内取各自支在 $E$ 上的有界频窗。以光滑窗在 $L^2((1+c+n_A)d^2p)$ 中逼近，(4) 的右侧趋零，因线性读数有号次高斯。左侧对 (5) 的积分可直接取极限，未对集合指标求导。$m$ 为偶数时，全部槽都属于 $E$ 的总动量零构形有正测度，其测度是 $\|{\bf1}_E^{\ast(m/2)}\|_2^2$。实解析性及正则区连通性迫使 (5) 在全正则区为零。奇数阶由翻号对称处理。

写 $R=e^{tA}$、$d=\det R$。沿 (5) 的流积分可见
$$
             \widehat{U_t f}(p)
                  =\sqrt{\frac{d\,c(Rp)}{c(p)}}\,\widehat f(Rp)
 \tag{6}
$$
保持正则区的全部磁矩。它也保持整个方差空间的内积。为去掉例外集，在全部槽避零处，按[真面动量稿的例外集一节](../../20261211-ising-kac-fold/generator/spectrum.md#例外集及场单位)以 $1-\zeta(L p_J)$ 逐个删掉真子集零和超平面附近。余下每个 $\zeta(Lp_J)$ 乘子是同时平移该组窗的快速下降平均，变换后对应平移 $R Lx$，因为式 (6) 把频率换为 $Rp$。固定 $x\ne0$ 时仍趋于无穷，因此混合与低阶等式逐次去掉全部截断。由方差稠密及有号次高斯，得到
$$
                          \xi(U_t f)\overset{\rm law}=\xi(f)
 \tag{7}
$$
对每个实方差窗成立。

## 长波包区分径向谱的各个方向

把 (6) 写成 $U_t f(x)=d^{-1}(Wf)(R^{-1}x)$，其中
$$
                  w(k)=\sqrt{\frac{d\,c(k)}{c(R^{-1}k)}}
$$
是 $W$ 的 Fourier 乘子。对 Fourier 支撑紧且避零的实 Schwartz 窗，$U_t f$ 同属该类。由 (7) 及[二维强源局部极限 (4)](../../20261211-ising-kac-fold/generator/pressure.md)，固定同一强度子列，存在偶凸函数 $\varphi$，$\varphi(0)=0$，在正半轴严格正，满足
$$
                      \int\varphi(f)=d\int\varphi(W f/d).
 \tag{8}
$$
$\varphi$ 在正半轴严格递增，因凸性给 $0<u<v$ 时 $\varphi(u)\le(u/v)\varphi(v)$。这里不要求 $w$ 径向。

取非零实 Schwartz 窗 $\psi$，Fourier 紧支。对固定 $k\ne0$，令 $f_L(x)=\psi(x/L)\cos(k\cdot x)$，$L$ 足够大。由乘子在 $\pm k$ 处的光滑性和偶性，对每个 $N$ 有
$$
      W f_L(x)=w(k)f_L(x)+O_{k,N}(L^{-1}(1+|x|/L)^{-N}).
$$
确实在两个小频带中换元到 $\psi$ 的固定支撑，乘子差及任意固定阶的换元后导数均为 $O(L^{-1})$。式 (8) 除以 $L^2$ 后误差趋零，因为 $\varphi$ 在有界区间 Lipschitz。改用变量 $y=x/L$，相位平均给
$$
                 B(1)=d\,B(w(k)/d),\qquad
 B(s)=\int_{\mathbb R^2}\frac1{2\pi}\int_0^{2\pi}
                  \varphi(s\psi(y)\cos u)\,du\,d^2y .
$$
在有界区域先用有限三角多项式一致逼近再作振荡积分，尾部用 $\psi$ 可积性。$B$ 在正半轴严格递增，故 $w(k)$ 与 $k$ 无关。然而磁质量谱
$$
               c(k)=\int\frac{d\rho(m)}{2\sqrt{|k|^2+m^2}}
$$
在半径上严格递减。若 $A^\circ\ne0$ 且 $t\ne0$，两枚同长的单位特征向量在 $R^{-1}$ 下长度不同，给出不同的 $w(k)$。矛盾，证明 (1)。

## 一致性与角向积分

对固定磁多项式 $P$，系数只用固定实光滑紧支窗，
$$
               (X,A)\longmapsto E_X[N_{A,X}(f)P]
$$
连续。第一项 $V_A$ 用单环总和的逐边公式、分离核导数传递和一致可积的 Wick 上盖。第二项用 (3)，先把频窗限在紧环带。该带上 $c_X$ 及其一阶导数局部一致收敛，因谱密度统一的高阶导数上盖与磁二点的分布收敛。高、低频尾用 $v_A$ 的统一界和 $c_X(p)\lesssim |p|^{-2}g_X(1/|p|)^2$。有号次高斯允许与 $P$ 配对。故 $\|N_{A,X}(f)\|_2$ 下半连续，因为可写成磁多项式的对偶范数，或将平方写成 $\sup_P(2E[N_A(f)P]-E P^2)$。归一实际切线紧集与无迹矩阵单位球面的积是紧的，由 (1) 得 (2)。反射消去 $A_2$ 与其余两项的交叉，四分之一转动消去 $A_1$ 与 $I$ 的交叉，八分之一转动交换两无迹范数，故得径向窗声明。

最后令 $v=v_I$。由 (3) 及径向性，
$$
 \begin{aligned}
     J_2(f)-2J_0(f)
       &=M_f-H_f+2\|S_2(f)\|_2^2\\
       &=M_f-H_f+2\int (1-v(p))^2c(p)|\widehat f(p)|^2
                                             \frac{d^2p}{(2\pi)^2}\\
       &\qquad +2\|N_{A_1}(f)\|_2^2+2\|N_{A_2}(f)\|_2^2 .
 \end{aligned}\tag{9}
$$
这里用[角向二阶式 (1)](angular.md)，两份无迹乘子的平方和正是 $(1-v)^2$。因此 (9) 超过仅由二点谱得出的前两项一个一致正量。此严格性在有尺度律的切线上仍然存在。它没有单独下盖 $J_2$，也没有证明[角向稿 (2)](angular.md)。
