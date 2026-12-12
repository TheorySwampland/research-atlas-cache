# 发散且次线性尺度上的条件模谱次序

Lacia，ising-c4-07。采用[中间高度 (1)–(7)](stream.md)的记号和候选输入，另用[截锥模谱 (2)](spectrum.md#结论)。$\mathfrak S$ 记录搬回的中心和按真长度归一的位置概率，$v$ 为单位迹质量标签。这里的条件指测度比较保留全部 $\mathfrak S$ 事件，未声称截锥模算子本身与有限光面的全部测量强交换。

## 结论

取 $1\ll\mathcal R_N\ll N$，$h=N/(2\mathcal R_N)$，$x>0$。沿一子列，有 $\mathfrak S\times[0,\infty)$ 上总量至多一的正测度 $Q_x$，可以同时满足以下三式。$r$ 表按 $\mathcal R_N$ 归一的模谱变量。没有记录 $r=\infty$ 处的标签。对任意 $F\in C(\mathfrak S)$，任意 $\Im z,\Im w>0$，
$$
 \boxed{\begin{split}
   &\big\langle m(Nx+hx z),\mathcal B_{Nx}(F)m(Nx+hx w)\big\rangle\\
   &\qquad\longrightarrow
        \int F(s)\exp\left(\tfrac i2(w-\bar z)r\right)dQ_x(s,r)
                               \quad\text{于 }L^1_{\rm loc}(dx).
 \end{split}}                                                       \tag{1}
$$
对任意 $0<x_1<x_2$、任一 Borel 事件 $D\subset\mathfrak S$ 和 $b\ge0$，
$$
 \boxed{\qquad
     Q_{x_2}(D\times[0,b])\ \le\ Q_{x_1}(D\times[0,b]).
       \qquad}                                                       \tag{2}
$$
可使对连续 $F$ 和 $q>0$ 的 Laplace 读数关于 $x$ 右连续。特别取 $F=1$、$z=w=iq$ 就是[截锥模谱 (2)](spectrum.md#结论)中的极限。沿同一子列对任意单迹波 $\Psi=\Psi_0(b_0,k,M)v$ 和连续 $L$ 于 $[0,\infty]$ 有
$$
 \boxed{\begin{split}
 \lim_N\langle\Psi,L(K_N^+/\mathcal R_N)\Psi\rangle
       =\int \bigg[\int L(r)dQ_x(s,r)
                     +(1-\|Q_x\|)L(\infty)\bigg]d\omega_\Psi,
       \qquad x=M^2/b_0 .
 \end{split}}                                                       \tag{3}
$$
$d\omega_\Psi=|\Psi_0|^2\,db_0\,dk\,dM/b_0$。因此在这些尺度上，固定中心和形状后，仍然可以用随 $x$ 非减的分位来耦合非负模谱。形状测量的物理解释及缺量上盖见[两端稿](edge.md)。

## 内积核的平移不变性

记 (1) 左边为 $K_N^F(x,z,w)$，先取 $F=G^2$，$G\in\mathcal G$。对角在 $L^1_{\rm loc}$ 相对紧，见[中间高度 (1)](stream.md#记号和结论)。取正紧区间、$z$ 和 $G$ 的可数穷尽及稠密表，选子列使全部这些对角在 $L^1_{\rm loc}$ 及几乎处处收敛。对几乎每个 $x$，核在 $(\bar z,w)$ 全纯且局部一致有界。任一子列有紧开拓扑的聚点，对角数据唯一确定聚点，因为在对角邻域的双幂级数可由对角上的实解析幂级数恢复。因此核在几乎处处 $x$ 收敛，亦在 $L^1_{\rm loc}$ 收敛。对连续 $F$ 用实函数的平方差与一致逼近，得到同一结论。

沿 $z,w$ 同时加固定实数 $a$。令 $x'=x(1+ha/N)$，两虚参数剩余项分别换成 $z/(1+ha/N),w/(1+ha/N)$。由 $h/N\to0$、内紧片 Cauchy 上盖和连续函数沿中心流的一致连续性，
$$
           K_N^F(x,z+a,w+a)-K_N^F(x',z,w)\to0
$$
在每个正紧 $x$ 段上一致。另一边用 $L^1_{\rm loc}$ 收敛和对固定极限函数的小伸缩连续性。对可数实 $a$ 再用连续性，得几乎每个 $x$ 的极限核同时平移不变。结合全纯性，它只依赖
$$
           \sigma=(w-\bar z)/(2i),\qquad \Re\sigma>0 .
$$
记为 $L_x(F,\sigma)$。在共同满测集上，对实 $F\ge0$，任意有限个 $q_i>0$ 的矩阵 $[L_x(F,(q_i+q_j)/2)]_{ij}$ 非负。这直接来自 $z=iq_i,\ w=iq_j$ 的原向量 Gram 矩阵。并有 $|L_x(F,\sigma)|\le\|F\|_\infty$。

## 从正核恢复有限模谱

固定上述 $x$ 和实 $F\ge0$。固定 $\delta>0$，记 $l_n=L_x(F,n\delta)$，$n\ge1$。以 $e_j$、$j\ge0$ 为形式基，置
$$
                   \langle e_i,e_j\rangle=l_{1+i+j}.
$$
这是非负内积，且形式移位 $S e_j=e_{j+1}$ 对称非负，用相应的两组 $q_i$ 即可。对有限向量 $u$，$\|S^n u\|$ 有界，且
$$
             \|S^n u\|^2\le\|S^{n-1}u\|\,\|S^{n+1}u\|\quad(n\ge1).
$$
故 $\|Su\|\le\|u\|$，包括 $\|u\|=0$ 的情形。商去零空间后 $S$ 延为正收缩。取 $e_0$ 的谱测度 $\lambda_\delta$，便有
$$
             l_n=\int_{[0,1]} u^{n-1}d\lambda_\delta(u).
$$
若 $\delta'=\delta/2$，多项式稠密给
$\lambda_\delta=(u\mapsto u^2)_*(u\,\lambda_{\delta'})$。故 $\lambda_\delta$ 无零点原子，$u^{-1}\lambda_\delta$ 借 $u=e^{-\delta r}$ 变为 $[0,\infty)$ 上同一正测度，沿 $\delta=2^{-j}$ 不变。其总量由 $l_1\le\|F\|_\infty$ 和单调收敛上盖。对所有 $q>0$ 的 Laplace 值由连续性确定，进而在右半平面全纯延拓。唯一性仍用单位区间的多项式稠密。

所得正测度按 $F$ 正线性。可先将 $r$ 积在 Borel 集 $B$ 上，再对 $F$ 用 Riesz 表示，得到 $\mathfrak S$ 上一份正测度，取 $B=[0,\infty)$ 时总量至多一。要核对联合测度，可在有限和 $\sum f_i(s)g_i(r)$ 上先把每个 $g_i$ 对 $r$ 一致近似成同一有限分割的简单函数。在每一块对 $f_i$ 用前述正测度，故联合泛函非负，范数至多一。对 $g_i\in C_0([0,\infty))$ 延拓即给 $Q_x$。所有紧支连续测试可由 $F(s)e^{-n r}$ 的有限和一致逼近，$n\ge1$，故关于 $x$ 的可测性也成立。由此得 (1)。

## 除掉一次 Laplace 参数

单有 $L_x(F,q)$ 随 $x$ 非增，不能推出 (2)。本步用到 (1) 中**两个独立的复参数**及角能量的非负性。

令 $\phi\in C_c^\infty(0,\infty)$ 非负，$F=G^2$。记 $v_N,G_N$ 同[中间高度稿](stream.md)。考虑核
$$
   B_N(z,w)=\int\phi(x)\frac h{N^2 x}
                         A(G_N(x)v_N(x,z),G_N(x)v_N(x,w))\,dx .
$$
它对任意有限组参数是非负 Gram 核，由[中间高度 (1)](stream.md#记号和结论)及 Cauchy 有局部一致上盖。每一份是关于 $(\bar z,w)$ 的全纯核，由角图内全纯性和固定紧区间积分得到。对角上按 (1) 的分布式及本页的极限，
$$
           \lim_N B_N(z,z)=
                -\frac1{\Im z}
                    \langle x\partial_x L_x(F,\Im z),\phi\rangle .
$$
唯一性同前。故整个右半平面核
$$
                  -\frac1\sigma\langle x\partial_x L_x(F,\sigma),
                                                  \phi\rangle        \tag{4}
$$
取在 $\sigma=(w-\bar z)/(2i)$ 时是非负 Gram 核。这里 $x\partial_x$ 作分布导数，实轴的 $x$ 正是物理比 $M^2/b_0$。由一致逼近，对所有连续 $F\ge0$ 亦有 (4)。

回到 $\sigma_{ij}=(q_i+q_j)/2$。任取复数 $a_i$，由 (4)，
$$
           \sum_{i,j}\bar a_i a_j
                        L_x(F,\sigma_{ij})/\sigma_{ij}
$$
有非增代表。对可数稠密表取共同 Lebesgue 点，再按连续性去掉可数限制。于是对其中任意 $x_1<x_2$，矩阵
$$
      \left[\frac{L_{x_1}(F,\sigma_{ij})
                       -L_{x_2}(F,\sigma_{ij})}{\sigma_{ij}}\right]_{ij}
                    \ \ge\ 0 .
$$
设 $T(b)=\int F(s)\mathbf1_{r\le b}\,d(Q_{x_1}-Q_{x_2})(s,r)$。矩阵各项是 $\int_0^\infty e^{-\sigma_{ij} b}T(b)\,db$。令 $q_j=1+2j$，$j$ 取非负整数。可得
$$
      \int_0^\infty e^{-b}|P(e^{-b})|^2 T(b)\,db\ge0
                                  \quad\text{对任意多项式 }P .
$$
故 $T\ge0$ 几乎处处，右连续性给全部 $b\ge0$。对任意连续 $F\ge0$ 使用此结论，即得 (2) 在上述时刻集上的版本。

为在全轴固定代表，由非增性对每个连续 $F\ge0$ 和 $q>0$ 取 $L_x(F,q)$ 的右极限。沿满测集从右趋近时，$Q_x$ 在有限 $r$ 的模糊聚点存在，且由这些测试唯一确定。用该聚点定义所有 $x$ 上的 $Q_x$。上述非负矩阵由逐项极限保持，故 (2) 对所有时刻成立。取形状和中心的有限 $r$ 边际在 $x\downarrow0$ 的单调极限为底测度，对任意缺量补至 $r=\infty$，可在有理 $x,b$ 上取 Radon–Nikodym 密度，保持全部次序。对 $b$ 从右延拓、按 $x$ 的 Laplace 右连续延拓，即给条件分布的共同非减分位。底测度总量不足一时余下部分可放在虚设标签、恒取 $r=\infty$。这仅是分布耦合。

最后 (1) 中取 $z=w=iq$ 和 $F=1$，以[截锥模谱 (2)](spectrum.md#结论)得 (3) 对 Laplace 测试成立。$x$ 边际相对 $dx$ 绝对连续，由有界性可以直接用 $L^1_{\rm loc}$ 收敛。再用 $e^{-r}$ 的多项式逼近，包含常数项，即得 (3)。

## 边界

(2) 只对同一子列、同一归一尺度 $\mathcal R_N$ 比较不同比值 $x$。既没有推得所有 $Q_x$ 相等，也没有证明 $r>0$ 的条件质量为零。若只知各单迹波的总模谱，可用截锥递增图比较无标签的分布。本页使用额外的角型耗散保留了形状和中心两个标签。
