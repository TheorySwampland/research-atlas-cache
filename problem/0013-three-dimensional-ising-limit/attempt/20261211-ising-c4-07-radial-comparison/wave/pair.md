# 截锥模差在分离磁点上的真空矩阵元

这是[主端](../ATTEMPT.md)尺度分支中的条件计算。坐标和单位完全取 c4-02 的[磁标量质量波 (1)–(6)](../../20261211-ising-c4-02-entropy/scalar.md)。用该稿的磁权概率 $\mu$、$1/2<d<3/4$ 和截锥模生成元差 $Q$。下式在直积分上读，积分中各切线的中心标签可以改变。上游稿均按候选使用。

## 判据

设 $\psi(s,y;r)$ 为位于空间点 $(s,y)$、带正虚时 $r$ 的磁点真空波。具体是 $e^{-r H}\phi(0,s,y)\Omega$，这里 $H$ 为时间平移生成元。纵坐标 $s$ 平行楔的空间法向，$y$ 平行零时楔棱。记
$$
 B_y(s,r)=\Re\langle \psi(s,y;r),Q\psi(s,0;r)\rangle,\qquad
 p=d\,2^{-2d-1}.
$$
本页用 $u=t-x,v=t+x$、$4ab=M^2+k^2$，$Q$ 为 $K(W)-K(C)$，其中 $W=\{u<0<v\}$，$C=W\cap I^+((u,v,y)=(-1,0,0))$。$K=-(2\pi)^{-1}\log\Delta$。用 [c4-02 的 $k(t)$](../../20261211-ising-c4-02-entropy/charge.md) 记同一取样下的截锥模期望，令 $K_*=\lim_{t\to\infty}k(t)\in[0,+\infty]$。

对任意 $s>0,r>0,y\in\mathbb R$，
$$
 \boxed{\displaystyle
 B_y(s,r)=\frac{1}{(4r^2+y^2)^d}
 \left(\frac{d r(y^2+4s^2)}{2(4r^2+y^2)}
                 -2^{2d}s\,k(s/r)\right).
 }                                                               \tag{1}
$$
所以任意固定 $s>0$、$y\ne0$ 都有
$$
 \lim_{r\downarrow0} B_y(s,r)
              =-\frac{2^{2d}s}{|y|^{2d}} K_* .                    \tag{2}
$$
此极限允许负无穷。故某一固定对 $(s,y)$ 上的 $\limsup_{r\downarrow0}B_y(s,r)\ge0$ 即足以推出 $K_*=0$。由[时间轴投影](../../20261211-ising-c4-02-entropy/axis.md)和[截锥判据](../../20261211-ising-c4-02-entropy/charge.md)，此时 $\operatorname{supp}\mu$ 中每条实际切线各自具有维数 $d$ 的伸缩律。反向，$K_*=0$ 时 (2) 在所有这样的点对上为零。正算子 $Q$ 在两枚不同向量上的实配对没有自动的正号。

## 参考差的核

沿用该端的参考 $Q_0=b(Y^2+h_0)$，其中 $Y=i\partial_k$，$Q=b(Y^2+h)$。取参考点波 $F(s,y;r)$，其 $J$ 像是 $\psi(s,y;r)$。省略外变量与单位张量的符号，写
$$
 \mathcal E_y(s,r)
    =\langle F(s,y;r),Q_0 F(s,0;r)\rangle
       -\langle \psi(s,y;r),Q\psi(s,0;r)\rangle.
$$
下列计算只需二次型。由[单向投影](../../20261211-ising-c4-02-entropy/scalar.md)及谱分层，$\|h^{1/2}Jf\|\le\|h_0^{1/2}f\|$，故内部差 $h_0-J^*hJ$ 为正型，不能直接认同为 $\mathcal K$ 上的算子差。

令 $\delta=d-1/2$，$z=(r+i s)/(4b)$，$f_z(M)=M^{d-1}e^{-zM^2}$。参考点波具体为
$$
 F(s,y;r)(b,k,M)
       =c_d e^{-r b+i b s-iky-z k^2} f_z(M)
$$
相对于 $db\,dk\,dM/b$。两边的 $bY^2$ 相消，余下
$$
 \mathcal E_y(s,r)=c_d^2\int_0^\infty\!\!db
         \int_{\mathbb R}\!\! dk\ e^{-2rb-r k^2/(2b)+iky}
       \big( \|h_0^{1/2}f_z\|^2-\|h^{1/2}Jf_z\|^2\big).
$$
括号按质量伸缩为 $b^{\delta-1}$ 乘与 $b,k$ 无关的数。这也可直接由 [Mellin 公式 (2)](../../20261211-ising-c4-02-entropy/mellin.md) 得到。因 $r>0$，各积分绝对收敛。先积 $k$ 得 $(2\pi b/r)^{1/2}e^{-b y^2/(2r)}$，再积 $b$，故
$$
         \mathcal E_y(s,r)=
            \left(\frac{4r^2}{4r^2+y^2}\right)^d\mathcal E_0(s,r).
                                                                    \tag{3}
$$
特别地该差在所有实 $y$ 上为实数。

在 $r=1$ 时，外变量 $e^{ibs}$ 对易 $Q,Q_0$，所以 $y=0$ 就是 [c4-02 的法向位移 (1)](../../20261211-ising-c4-02-entropy/charge.md)。参考期望为 $p(1+s^2)$，真实期望为 $p s^2-s k(s)$。按长度换元并用磁权的直积分酉，
$$
               \mathcal E_0(s,r)=r^{1-2d}\big(p+(s/r)k(s/r)\big).
                                                                    \tag{4}
$$
这里 $s$ 是空间位移，对 $u$ 的改变为 $-s$。因值域内 $b$ 与内部 $h$ 强对易，需要的真空矩阵元与该稿的法向平移确切相同。

## 参考项及核验

设 $D_y=4r^2+y^2$。两枚参考点波的内积为 $D_y^{-d}$。用右端插槽的 $u$ 变量微分，得
$$
 \langle F(s,y;r),a F(s,0;r)\rangle=2dr D_y^{-d-1}.
$$
确实差点为 $(2ir,2ir,-y)$，核是 $(-\Delta u\Delta v+\Delta y^2)^{-d}$，$a$ 对应 $-i\partial_{\Delta u}$。再用[磁标量 (4)](../../20261211-ising-c4-02-entropy/scalar.md)，右端 $y$ 坐标零、$u=ir-s$，所以
$$
 \Re\langle F(s,y;r),Q_0 F(s,0;r)\rangle
       =D_y^{-d}\left(dr+\frac{2dr(s^2-r^2)}{D_y}\right).
$$
扣除 (3)–(4) 即得 (1)。

* $y=0$ 时 (1) 回到 $r^{1-2d}(p(s/r)^2-(s/r)k(s/r))$。
* $s=0$ 时直接取 $\mathcal E_0(0,r)$ 可从 (3) 得 $\mathcal E_0(0,r)=r^{1-2d}\mathcal E_0(0,1)$，不能把 $s\, k(s/r)$ 直接改成零。本文只在 $s>0$ 使用 (1)。
* 对任意两枚非负、不恒为零、支撑相隔正距的光滑横向窗，(1) 的实部也可积分。若左右纵深同为 $s$，横向位置分别为 $y,y'$，共同平移会在两边带来相同的横向质心项，故 (3) 只依赖 $y-y'$。参考项是 $Q_0$ 对右端点的一阶微分，实部在分离处一致为 $O(r)$。故 (2) 成为 $-2^{2d}s K_*$ 乘两窗在核 $|y-y'|^{-2d}$ 上的严格正配对。此处没有令真正锐时的单独线窗作用于真空。
* 结合 [Mellin 精确式 (4)](../../20261211-ising-c4-02-entropy/mellin.md)，(2) 亦等于
$$
       -\frac{s}{2|y|^{2d}}
            \lim_{N\to\infty}\frac1{\log N}\int_1^N D(\xi)\,d\xi .
$$
这里的 $D(\xi)$ 取该稿定义。上述换算已逐项自查。没有用配分函数微分或多条光线交换，亦未证明本页所需的下界。
