# 每个非空零旋转频带都检出同一缺陷

Lacia，ising-max-02。沿用[反向零旋转 (1)–(5)](tilt.md)（Git blob 9b308277c1b0）和它的实际切线候选输入。再用 [2442d899 的强副本及一致热分片](../glancing/uniform.md)、[热圆盘的连续性](../glancing/disk.md)。单条切线的磁质量可以奇异。以下只对标量磁输出作 Fourier 变换。

## 一份分离频带

令 $y=k/a$，于是 $db\,dk/b=da\,dy$ 且 $U_v$ 令 $y\mapsto y+v$。沿 $y$ 作酉 Fourier 变换，变量为 $n$，$N$ 化为乘以 $n$。以
$$
           \psi_X=e^{-a}\Pi Q_+ e^{-a-b}\Phi_X
$$
为普通物理探针。给定任一非空有界开段 $I\Subset (0,\infty)$，存在有界非负函数 $S_I$ 使所有 $R\ge1$ 有
$$
 \boxed{\begin{aligned}
   \left|\|\mathbf1_{N\in RI}\psi_X\|
                   -g_X(R)S_I(X_R)\right|&\le C_I/R,\\
       S_I(Y)=0\quad &\Longleftrightarrow\quad
                       Y\text{ 的全场律伸缩协变}.
 \end{aligned}}                                                       \tag{1}
$$
$S_I$ 下半连续，在每个固定点连续。沿任一列 $R_j\to\infty$、$X_j$ 可变，
$$
     \|\mathbf1_{N\in R_j I}\psi_{X_j}\|=o(g_{X_j}(R_j))
       \quad\Longleftrightarrow\quad
         (X_j)_{R_j}\text{ 的每个聚点均为固定点}.                  \tag{2}
$$
结论允许取负频段。只须在某一无界序列、某个非空相对窄带取得一致的严格小量，即得全部实际切线固定，按[全格距接口](../glancing/family.md#全格距混合矩及正归一化)推出 C。因为 $g_X(R)\gtrsim R^{-\beta}$，共同 $o(R^{-\beta})$ 也足够。未声称固定切线的**未投影**谱总有相同尾幂。

## 无截止的谱

把旋转稿 (2) 的 $F_X$ 写为
$$
                  F_X=\psi_X+V_X,\qquad V_X=(1-e^{-b})F_X .
$$
$\|\partial_y V_X\|\le C$ 由该稿 (3)。在 $n\ne0$ 定义
$$
       \widehat F_X(n)=\widehat\psi_X(n)+(in)^{-1}
                                       \widehat{\partial_y V_X}(n),
       \qquad
       d\mathcal L_X(n)=\|\widehat F_X(n)\|_{L^2(da\,d\rho_X)}^2\,dn .
                                                                    \tag{3}
$$
故 $\int\min(1,n^2)d\mathcal L_X\le C$，且测度偶，因为 $F_X$ 对 $y$ 偶。局部可在 $a,m$ 的正紧片上直接读成温和分布的 Fourier 变换离开零点的部分。由 $y$ 的积分和 Fourier 等距性，
$$
 \begin{aligned}
      \|(U_v-I)F_X\|^2&=2\int(1-\cos(vn))\,d\mathcal L_X(n),\\
      \mathcal L_X(RB)&=K_X(R)\mathcal L_{X_R}(B)
                       \qquad(0\notin\overline B,\ R>0).
 \end{aligned}                                                       \tag{4}
$$
第二式对 Borel 集成立，按旋转稿 (4) 的换元，$y$ 换成 $y'/R$，质量谱与 $dy$ 之积换成 $K_X(R)$ 乘新测度。也可先对离零 Fourier 测试使用此式。于是取 $S_I(X)=\sqrt{\mathcal L_X(I)}$，由 (3) 去掉 $V_X$ 即得 (1) 的误差。

## 无开隙

在任意正紧盒 $a,m\in[c,C]$ 上，(3) 的 $\widehat F_X$ 在 $n>0$ 有 $L^2(da\,d\rho_X)$ 值实解析代表。事实上 $|y|$ 足够大时
$$
         t=\frac{1}{a y^2+m^2/a},\qquad
         F_X=e^{-2a}\left(1-2a+2t m^2+\frac{e^{tm^2}}{2t}h_t(m)\right).
$$
可将正尾的 $y$ 变入以实轴正向为中的小扇区，负尾用偶性。此处 $h_t$ 的参数也随质量变。给出一个避免点值选取的细节。取 $t_0=1/(a y^2)$。在 $|t-t_0|\le c_0|t_0|$ 上，$h_t$ 二次范数不超过 $C |t_0|h_X(1/\sqrt{|t_0|})$，由旋转稿的长度分片在小复扇区内成立。对 $t_0$ 作 Taylor 展开，各项乘以随 $m$ 变的 $(t-t_0)^j$，因 $|(t-t_0)/t_0|\le C_{c,C}|y|^{-2}$ 而在质量盒的二次范数中一致收敛。得到所需尾部的全纯性和多项式增长。实轴上与原式一致，可先对质量取可测的解析版本，或用关于实 $t$ 的一阶 Sobolev 控制确认代入。

采用核 $e^{-iny}$，把正尾转向下方小角，负尾转向上半方向的正半轴参数（即负尾的 $y$ 也向下）。在任意正 $n$ 的一个复邻域上有一致指数衰减。严格地先加 $e^{-\epsilon |y|}$，在各半轴取解析延拓，把积分转到带短连接弧的射线，再令 $\epsilon\downarrow0$。实频紧支测试时由温和收敛确定同一分布，旋转后的积分则在正频复邻域局部一致收敛。中间有界段用普通平方可积性。负频由偶性。这证明声称的解析性。

若 $\mathcal L_X(I)=0$，则在每个正紧盒上由解析性知全部 $n\ne0$ 均为零。穷尽盒并用 (4)，得到旋转稿 $D(X)=0$，从而固定。反向即该稿固定时 $F_X$ 与 $y$ 无关的公式。这里不要求整份未截断谱密度在实半轴连续。

## 变化切线

取 Fourier 测试光滑紧支于 $I$，$a,m$ 也光滑紧支于正轴。其范数和对 $F_X$ 的配对均随 $X$ 连续。范数用质量谱弱收敛，配对先截 $y$，回到 $b,k$ 变量，$b$ 有正下界与有限上界。此时只需共同测试 $J_X g$ 与 $Q U(t)$ 的配对，后者的连续性由各有限长度片上的光滑外截断及快降余项得到。$y$ 尾用上述正紧盒多项式界统一支付。由这些测试的稠密性，$S_I$ 为下半连续函数。

若 $X_i\to X$ 且 $X$ 固定，旋转稿的 $F_{X_i}$ 在任意 $0<b_1<b<b_2$ 片上**强**趋近 $X$ 的参考公式。确切地，若 $d_0$ 是固定点的指数减半，在各自质量空间中减去
$$
             e^{-2a}(1-2a+2d_0)
$$
则片上的普通二次范数趋零。由 $Q U(t)$ 强连续与固定时 $Q U(t)=4t(d_0-tH)U(t)$，先在全内部空间减，再作收缩投影。将差在 $b$ 小端光滑截取，普通范数由旋转稿 (3) 一致小。大端光滑截取后 $N$ 导数范数一致小，故在 $I$ 上也一致小。参考项本身的 $N$ 导数为零，截断导数仍有 (3) 的上盖。因而 $S_I(X_i)\to0$。结合紧性即得 (2)。
