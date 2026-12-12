# 独立高斯三次式的平方在四次转移受限时趋于标量

**结论**　取 $n\ge4$ 根 Majorana，允许任意辅助空间，$\Gamma_S$ 是 [source.md](source.md) 中的 Hermitian 乘积，在辅助因子上取恒等。令 $m_j=\binom nj$，定义

$$
 \Phi_j(X)=\frac1{m_j}\sum_{|S|=j}\Gamma_S X\Gamma_S,\qquad
 Y=\frac1{\sqrt{m_3}}\sum_{|J|=3}g_J\Gamma_J ,
$$

其中 $g_J$ 是独立标准实高斯。设 $P$ 为预选正交投影，$\operatorname{rank}P\le e^{a n}$，并且

$$
 \|P\Phi_4(P)P\|\le u_0,\qquad 0\le u_0\le1,\qquad h=u_0+n^{-1}.
$$

对任意固定 $a,b>0$，以至少 $1-e^{-bn}$ 的概率，

$$
 \boxed{\quad
 \|P(Y^2-I)P\|\le\frac{C_{a,b}}{\sqrt{\log(2+1/h)}}.
 \quad}
 \tag{1}
$$

常数与投影和辅助空间无关。可以条件于独立的背景，并按需要放大 $b$ 支付至多 $\exp(O(n))$ 个投影。这里 $Y$ 的系数是实高斯，结论控制的是平方。两个独立三次式的交换子不由 (1) 控制。

特别地，设 $B$ 为与三次系数独立的自伴背景，在至多 $e^{a n}$ 维物理空间上令

$$
 \mathcal T_B(X)=\frac1T\int_0^T e^{itB}X e^{-itB}\,dt .
$$

若给定 $B$ 满足 $\|m_4^{-1}\sum_{|S|=4}\mathcal T_B(\Gamma_S)^2\|\le C/T$，$1\le T\le n$，则以同样的条件概率

$$
 \boxed{\quad
 \|\mathcal T_B(Y^2-I)\|\le C_{a,b,C}/\sqrt{\log(2+T)} .
 \quad}
 \tag{2}
$$

确实，取等距映射 $V\psi(t)=T^{-1/2}e^{-itB}\psi$ 到 $L^2([0,T])$ 与物理空间的张量积，令 $P=VV^\ast$。有 $V^\ast (I\otimes X)V=\mathcal T_B(X)$，故 (1) 正好适用。$P$ 只需有界秩，包含它的辅助空间不受限。末节说明在 [#63](../../problem.md) 中删去一根方向的背景同时满足这里所需的条件。

## 预备估计

若 $Y_0=\sum_J y_J\Gamma_J$ 是实系数三次式，记 $D_i(Y_0)=\{\gamma_i,Y_0\}/2$。这是 Hermitian 二次式，并且

$$
 \sum_i D_i(Y_0)^2=Y_0^2+2\|y\|_2^2 I,\qquad
 \sum_i\|\operatorname{coeff}(D_i(Y_0))\|_2^2=3\|y\|_2^2 .
 \tag{3}
$$

见 [response.md (8) 的证明](response.md)。下面写 $\|X\|_{L^p({\rm op})}=(\mathbb E\|X\|^p)^{1/p}$。对 $n$ 或 $2n$ 根 Majorana 上的任意三次高斯和

$$
 Y_0=\sum_{|J|=3} t_J z_J\Gamma_J,\qquad
 |t_J|\le C_0 n^{-3/2},
$$

其中 $z_J$ 独立标准实高斯，允许个别 $t_J=0$，有

$$
 \|Y_0\|_{L^{4n}({\rm op})}\le C_{C_0}.
 \tag{4}
$$

给出自足证明。先注意任意这样的 Clifford 算符范数可在维数至多 $2^{2n}$ 的表示上检验。事实上，任一向量在所有单项式作用下张成的不变空间维数至多是单项式数。也可直接将抽象系数空间以单项式作正交基，用左乘的正则表示。任意表示都受正则表示的范数上界控制，因为正则表示忠实，若某自伴算符的谱避开 $\lambda$，其逆 $(X-\lambda)^{-1}$ 在有限维代数中是 $X$ 的多项式，可映至任意表示。

取独立副本 $Y_0'$。条件 Jensen 不等式和对两组高斯作 $45$ 度旋转给

$$
 \|Y_0^2-\mathbb E Y_0^2\|_{L^{2n}({\rm op})}
 \le\|Y_0^2-(Y_0')^2\|_{L^{2n}({\rm op})}
 =\|\{Y_0,Y_0'\}\|_{L^{2n}({\rm op})}.
$$

固定 $Y_0$，用 [direction.md (4)](direction.md) 的 Gaussian 矩阵迹矩估计。其方差满足

$$
 \left\|\sum_J t_J^2\{\Gamma_J,Y_0\}^2\right\|
 \le \frac{C}{n}\left\|\sum_i D_i(Y_0)^2\right\|.
$$

确实，按三个位置展开 $\{\gamma_i\gamma_j\gamma_k,Y_0\}$，三项分别含 $D_i(Y_0)\gamma_j\gamma_k$、$\gamma_i D_j(Y_0)\gamma_k$、$\gamma_i\gamma_jD_k(Y_0)$，常数与符号省略。用三倍模平方和，对每一项先固定另两根标签，对含 $D$ 的标签求和，故付 $O(n^2)$ 而 $t_J^2=O(n^{-3})$。由 (3)、$\mathbb E Y_0^2=(\sum_J t_J^2)I$，以及 $\|\sum_J t_J^2 z_J^2\|_{L^{2n}}\le C$，得到

$$
 \|Y_0\|_{L^{4n}({\rm op})}^2
 \le C+C\left(1+\|Y_0\|_{L^{4n}({\rm op})}^2\right)^{1/2}.
$$

这里系数平方和的矩界可将其上界为 $C n^{-3}$ 乘以 $\binom{2n}3$ 个高斯的卡方变量，取卡方矩即可。这证明了 (4)。

## 一组二次高斯矩阵的共同列

令 $I$ 在本节遍历二元组，取独立标准高斯 $x_{aI}$，$1\le a\le n$，定义

$$
 D_a=\frac1{\sqrt{m_3}}\sum_I x_{aI}\Gamma_I .
$$

有

$$
 \left\|\sum_a D_a^2\right\|_{L^n({\rm op})}\le C.
 \tag{5}
$$

在独立的另一份 $n$ 维方向上取 $\xi_1,\ldots,\xi_n$，与原方向反对易。$Y_\ast=\sum_a \xi_a D_a$ 是 $2n$ 根 Majorana 上的三次高斯和，满足 (4) 的系数条件，并且 $\{\xi_a,Y_\ast\}/2=D_a$。对 $Y_\ast$ 用 (3)，保留这些项，再用 (4)，得到 (5)。这一证明可在扩充的正则表示上进行，原空间中的算符范数受其上界控制。

记 $W=\Phi_2(P)$，$0\preceq W\preceq I$。因两个独立均匀二元组相交的概率为 $O(1/n)$，在不交事件上对应共轭的合成就是均匀四次共轭，有

$$
 \|P\Phi_2(W)P\|\le u_0+C/n\le C h .
 \tag{6}
$$

以下要证明

$$
 \boxed{\quad
 \left\|\sum_a P D_a W D_a P\right\|_{L^n({\rm op})}
 \le \frac{C_a'}{\log(2+1/h)} .
 \quad}
 \tag{7}
$$

常数中的 $a$ 仅指秩上界的固定指数。若 $P=0$ 则直接成立。令

$$
 U_I=m_3^{-1/2} W^{1/2}\Gamma_I P,\qquad
 X_a=\sum_I x_{aI} U_I,\qquad
 Z=\sum_a X_a^\ast X_a,\qquad
 R=\left\|\sum_a X_a X_a^\ast\right\|.
$$

$Z$ 作用在 $\operatorname{ran}P$ 上。由 (5)、(6) 有

$$
 \left\|\sum_I U_I^\ast U_I\right\|\le C h/n,\qquad
 \left\|\sum_I U_I U_I^\ast\right\|\le C/n,\qquad
 \|R\|_{L^n}\le C.
 \tag{8}
$$

第三式使用 $\sum_a X_a X_a^\ast\preceq W^{1/2}\sum_a D_a^2 W^{1/2}$。保留这个共同行方差的矩界是关键。若先对各 $X_a$ 分别取算符范数再求和，会损失所需的因子。

### 分部积分

取 $p=n$，令 $\tau$ 为 $\operatorname{ran}P$ 上的归一化迹，$z=(\mathbb E\tau Z^p)^{1/p}$，$C_{aI}=U_I^\ast X_a$。由 (8) 分别有

$$
 \sum_{a,I} C_{aI}^\ast C_{aI}\preceq (C/n) Z,\qquad
 \sum_{a,I} C_{aI} C_{aI}^\ast\preceq (C h/n) R I_{\operatorname{ran}P}.
 \tag{9}
$$

将 $\tau Z^p=\sum_{a,I} x_{aI}\tau C_{aI}Z^{p-1}$ 对高斯分部积分。导数作用在 $C_{aI}$ 的贡献为 $\sum_{a,I}\mathbb E\tau U_I^\ast U_I Z^{p-1}\le C h z^{p-1}$。其余项来自 $\partial_{x_{aI}} Z=C_{aI}+C_{aI}^\ast$。对 $k+l=p-2$ 记

$$
 T_{kl}=\sum_{a,I}\tau(C_{aI} Z^k C_{aI}^\ast Z^l).
$$

没有星号的对应项按 Hilbert–Schmidt Cauchy–Schwarz 至多为 $(T_{kl}+T_{lk})/2$，故

$$
 z^p\le C h z^{p-1}+2\sum_{k+l=p-2}\mathbb E T_{kl}.
$$

在 $Z$ 的本征基中对非负权和使用 Hölder，再用 (9)，得

$$
 \begin{aligned}
 T_{kl}
 &\le\left(\sum_{a,I}\tau C_{aI}^\ast C_{aI} Z^{p-2}\right)^{k/(p-2)}
       \left(\sum_{a,I}\tau C_{aI} C_{aI}^\ast Z^{p-2}\right)^{l/(p-2)}\\
 &\le\frac Cn(\tau Z^{p-1})^{k/(p-2)}
              (h R\,\tau Z^{p-2})^{l/(p-2)} .
 \end{aligned}
$$

端点只取有正指数的因子。由 $\tau Z^q\le(\tau Z^p)^{q/p}$ 和 $\|R\|_{L^p}\le C$，记 $\theta=l/(p-2)$ 后，有 $\mathbb E T_{kl}\le(C/n) h^\theta z^{p-1-\theta}$。若 $z>0$，

$$
 z\le C h+\frac Cn\sum_{l=0}^{p-2}(h/z)^{l/(p-2)} .
 \tag{10}
$$

若 $h$ 有正常数下界，(5) 直接足够。若 $h$ 小且 $z\le\sqrt h$，则已有所需估计。否则右侧等比和至多为 $1+2(p-2)/\log(1/h)$。因 $h\ge1/n$，得到 $z\le C/\log(2+1/h)$。从归一化迹矩到 $L^p$ 算符范数只需乘 $(\operatorname{rank} P)^{1/p}\le e^a$。这证明 (7)。

## 回到三次式的平方

令 $\widetilde D_a=D_a(Y)$，它的二次系数与前一节的 $D_a$ 不同，一条三元组系数出现在三行。将全部二次系数排成一个向量，其协方差至多为 $(3/m_3) I$，因为不同三元组的复制位置不交，每列恰有三个符号项。故可用独立高斯补齐，使所得向量与 $(\sqrt3 D_a)_a$ 的系数同分布。对列算符 $(W^{1/2}\widetilde D_aP)_a$ 的范数的 $2n$ 次幂作条件 Jensen 不等式，由 (7) 得

$$
 \left\|\sum_a P\widetilde D_a W\widetilde D_aP\right\|_{L^n({\rm op})}
 \le \frac{C_a'}{\log(2+1/h)} .
 \tag{11}
$$

若 $D$ 是二次式，记其反对称系数矩阵为 $B$。对 $I=\{i,j\}$，用 $[D,\gamma(v)]=2i\gamma(Bv)$、$\Gamma_I=i\gamma_i\gamma_j$，得

$$
 \sum_I\|[D,\Gamma_I]\|^2\le C n\|\operatorname{coeff}(D)\|_2^2.
$$

将 $P\{D,\Gamma_I\}P$ 写成 $2P\Gamma_I D P+P[D,\Gamma_I]P$，对两项用两倍模平方和。由 $W=\Phi_2(P)$ 和 (3)，

$$
 \begin{aligned}
 \left\|\frac1{m_3}\sum_{a,I}
       \big(P\{\widetilde D_a,\Gamma_I\}P\big)^2\right\|
 &\le\frac Cn\left\|\sum_aP\widetilde D_aW\widetilde D_aP\right\|
       +\frac C{n^2}\|\operatorname{coeff}(Y)\|_2^2 .
 \end{aligned}
 \tag{12}
$$

故 (12) 的左侧在 $L^n$ 下至多为 $C_a'/(n\log(2+1/h))$。

取独立副本 $Y'$，$y,y'$ 表示相应三次系数。由 $\mathbb E Y^2=I$ 和 (4) 证明中的旋转，

$$
 \|P(Y^2-I)P\|_{L^{2n}({\rm op})}
 \le \|P\{Y,Y'\}P\|_{L^{2n}({\rm op})}.
$$

对 (3) 极化，有

$$
 \{Y,Y'\}=\sum_a\{\widetilde D_a,D_a(Y')\}-4\langle y,y'\rangle I .
$$

标量项的 $L^{2n}$ 范数至多为 $C\sqrt{n/m_3}$，先给定 $Y$ 后用标量高斯矩即可。第一项压缩后，给定 $Y$ 是以 $Y'$ 为变量的 Hermitian 高斯和。每个高斯的矩阵系数是 $m_3^{-1/2}$ 乘以 (12) 中的三个反对易子压缩的带符号和，故条件方差范数至多为 (12) 左侧的三倍。用 [direction.md (4)](direction.md)，取矩阶 $2n$，再去掉条件，得到

$$
 \|P(Y^2-I)P\|_{L^{2n}({\rm op})}
 \le \frac{C'_a}{\sqrt{\log(2+1/h)}} .
$$

Markov 不等式给出 (1) 所述任意指数常数的失败率。

## 删去一根方向的背景

取 [retarded.md](retarded.md) 的物理归一化 $h_{\rm phys}=\sqrt N H/4$。本节 $n=N-1$，$M=\binom{N-1}3$。为避免与前面误差参数混淆，在本节始终用 $h_{\rm phys}$ 表示 Hamiltonian。对任意实单位向量 $v$，记

$$
 \gamma_v=\gamma(v),\qquad
 Y_v=i[h_{\rm phys},\gamma_v],\qquad
 W_v=\tfrac12(h_{\rm phys}-\gamma_v h_{\rm phys}\gamma_v)
       =\tfrac i2\gamma_v Y_v,\qquad
 B_v=h_{\rm phys}-W_v .
 \tag{13}
$$

对每个固定 $v$，在以 $v$ 开头的正交基中，$B_v$ 恰为不含该标号的所有四次项之和，$Y_v$ 是其余 $n$ 根上的独立标准实高斯三次式，归一化系数为 $1/\sqrt M$。这可由四形式正交旋转不变性和逐项交换直接核对。尤其 $B_v$ 与 $Y_v$ 独立。$W_v$ 的符号由 $\{\gamma_v,Y_v\}=0$ 确定。

存在绝对常数 $c,c_0,C>0$，以至少 $1-Ce^{-cN}$ 的概率，对全部 $v$ 与 $1\le T\le c_0\log N$ 同时成立

$$
 \boxed{\quad
 \left\|\binom{N-1}4^{-1}
 \sum_{\substack{|S|=4\\S\text{ 在 }v^\perp\text{ 内}}}
       \mathcal T_{B_v}(\Gamma_S)^2\right\|\le C/T .
 \quad}
 \tag{14}
$$

和式取 $v^\perp$ 内任一正交基，不依赖选择。证明只取一次 [retarded.md (2) 及条带估计](retarded.md) 的好事件，以下 $\alpha_t$ 表示 $h_{\rm phys}$ 的演化。由 [diffusion.md (3)](diffusion.md)，$\alpha_t(\gamma_v)$ 在固定复条带上同时对所有 $v$ 有常数范数界。其一次导数在稍窄条带上也有此界，故由 (13)，$\alpha_t(W_v)$ 在该稍窄条带上一致有界。它是偶算符，在 $t=0$ 时只有四阶分量。

按 [retarded.md (4)–(6)](retarded.md) 的圆盘展开，$\|\mathcal N\alpha_t(W_v)\|+\|\mathcal N\alpha_t(W_v^2)\|\le C e^{CT}$ 对实 $|t|\le T$ 成立，$\mathcal N$ 乘以 Clifford 阶数。这里平方的初始阶数至多八，演化仍有相同条带内的常数范数界。对偶 Hermitian 算符 $Z$，逐阶展开有

$$
 \sum_i[Z,\gamma_i]^\ast[Z,\gamma_i]
 =2\big(Z\mathcal N Z+(\mathcal N Z)Z-\mathcal N(Z^2)\big).
$$

于是 $\|\sum_i[W_v,\alpha_t(\gamma_i)]^\ast[W_v,\alpha_t(\gamma_i)]\|\le C e^{CT}$，这是把 $W_v$ 反向演化后应用上式。对四根的有序乘积按四个位置分别求交换子，每个位置先固定另外三根再求和，得在全部 $N$ 根上

$$
 \left\|\binom N4^{-1}\sum_{|S|=4}
 [W_v,\alpha_t(\Gamma_S)]^\ast[W_v,\alpha_t(\Gamma_S)]\right\|
 \le C e^{CT}/N .
$$

用 Duhamel 公式将 $B_v$ 的演化与 $\alpha_t$ 相减，外侧时间演化只作共同酉共轭。故对时间平均列用三角不等式后，两个平均列按 $\binom N4^{-1/2}$ 归一化的算符范数之差的绝对值至多 $C e^{CT}/\sqrt N$。由 [retarded.md (2)](retarded.md)，取 $c_0$ 足够小得全体 $N$ 根的四次平均平方和范数至多 $C/T$。改用适配 $v$ 的正交基后，删掉含 $v$ 的各项只会使正矩阵和减小，归一化变化为常数倍以内。故得 (14)。

### 条件概率如何合并

取固定的 $1\le T\le c_0\log N$，可以依赖 $N$。对每个确定的 $v$，取 $\mathcal G_v$ 为其 $B_v$ 满足 (14) 的事件，只依赖于 $B_v$。由 (2)，对任意 $b>0$，

$$
 \Pr\left\{\mathcal G_v,\
   \|\mathcal T_{B_v}(Y_v^2-I)\|>
      C_b/\sqrt{\log(2+T)}\right\}\le e^{-bN}.
 \tag{15}
$$

这里把 (2) 的指数常数略增，以适应 $n=N-1$。对预先指定的 $\exp(O(N))$ 个 $v$，只须将 (15) 逐项相加，再加一次 (14) 的共同坏概率。时间取至多多项式个预定值时也可在 (15) 中一起取并集。若直接算到此步，平均所用的背景为 $B_v$。要在完整 $h_{\rm phys}$ 演化下得到对应结论，还须比较 $Y_v^2$ 在两种演化下的差。
