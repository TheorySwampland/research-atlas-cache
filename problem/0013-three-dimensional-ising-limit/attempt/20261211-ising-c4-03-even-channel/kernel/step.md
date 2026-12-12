# 固定一次向内楔映射的反射相关

取 c4-02 的[磁二点加权][weight]、[截锥模群][cap]、[磁标量投影][scalar]和[时间轴判据][axis]的候选输入。只用磁场生成的网。固定所得概率 $\mu$ 与 $1/2<d<3/4$，使直积分中轴距为 $r$ 的磁二点为 $r^{-2d}$。此概率可以不伸缩不变。本页的结论针对 $\operatorname{supp}\mu$，尚未涵盖所有轨道。

## 反射相关

取 $u=t-x,\ v=t+x$，横向坐标 $y$，实平移相位为 $a u+b v-k y$，$4ab=M^2+k^2$。令 $W=\{u<0<v\}$，$J_W,\Delta$ 分别为真空楔模共轭与模算子。记 $Q$ 为[截锥稿 (1)][cap]中楔与顶点 $(-1,0,0)$ 的未来截锥之正模差，坐标按 $(u,v,y)$。固定任意 $s>0$，令
$$
 \begin{gathered}
     c=\tanh(s/2),\qquad l=\sinh s,\\
     U=e^{-ic a}e^{il Q}e^{-ic a},\qquad
     S=e^{-c a} e^{-l Q} e^{-c a}.
 \end{gathered}                                                    \tag{1}
$$
每个酉因子将右楔代数共轭入自身，且保持真空。$S$ 为正自伴收缩。

在零时右半面取 $p=(x,y)=(1,0)$，$\psi=e^{-(a+b)}X_0(0)\Omega$ 为一枚单位虚时磁波。写
$$
                 R_n=\frac{\langle\psi,S^n\psi\rangle}
                                    {\|\psi\|^2},\qquad n\ge1.
$$
有
$$
 \boxed{\qquad
    e^{-dns}\le R_1^n\le R_n=o(e^{-ns/2}) .
 \qquad}                                                         \tag{2}
$$
若 $R_1=e^{-ds}$，则 $\operatorname{supp}\mu$ 上每条切线按同一 $d$ 伸缩。若有一条切线不服从该尺度律，则存在 $e^{-ds}<\rho<e^{-s/2}$ 和一枚**固定**有界自伴翻号奇算子 $A$，可选为 $p$ 的任意指定邻域内一枚非负磁窗的对称截断，使
$$
 \boxed{\quad
       \langle J_W A\Omega, U^n A\Omega\rangle
          \ge \rho^n\|\Delta^{1/4}A\Omega\|^2>0
                              \qquad (n\ge1) .
 \quad}                                                          \tag{3}
$$
左边是左半面反射窗与右楔内第 $n$ 次共轭的真空相关，逐纤维后按 $\mu$ 积分。两算子对易。在 [c4-07 全部非真空无零壳][zero]的进一步输入下，对每枚这样的 $A$，左边仍为 $o(e^{-ns/2})$。

## 模四分之一的转动

令 $B=-\log\Delta/(2\pi)$。按[截锥稿][cap]，推进 $e^{itB}$ 把 $a,Q$ 分别共轭成 $e^{-t}a,e^t Q$。对任一 $\xi\in\operatorname{Dom}\Delta^{1/4}$，有
$$
       U\xi\in\operatorname{Dom}\Delta^{1/4},\qquad
                  \Delta^{1/4} U\xi=S\Delta^{1/4}\xi .
$$
确实 $e^{izB}\xi$ 在 $0\le\Im z\le\pi/2$ 有界、内部全纯。左乘
$$
                 e^{-ic e^{-z}a}\,e^{il e^z Q}\,e^{-ic e^{-z}a}
$$
各因子均收缩，实轴上给 $e^{izB}U\xi$。以 $B$ 的有界谱带投影后用解析唯一性，再去带即可。迭代并用自伴元的 Tomita 等式 $\Delta^{1/2}A\Omega=J_W A\Omega$，得到
$$
       \langle J_W A\Omega,U^n A\Omega\rangle
          =\langle\Delta^{1/4}A\Omega,S^n\Delta^{1/4}A\Omega\rangle .
                                                                    \tag{4}
$$

对 $p$ 附近支撑缩小的平面磁概率窗，先撤去对称截断，其真空向量在 $\Delta^{1/4}$ 图内收敛，由 Tomita 等式、二次矩和谱 Cauchy 得出。再缩小窗，由 [t13v 楔转动 (2)][wedge]，转过 $\pi/2$ 的向量趋于 $\psi$，范数平方趋于 $2^{-2d}$。对有限小窗先用真面迹存在，转后收敛只涉及正距的二点。此两步在直积分成立。

## 单步的严格不等式

用 [磁标量稿 (1)–(6)][scalar] 的表示。参考空间为 $L^2(db\,dk\,dM/b)$，$J=1\otimes J_{\rm int}$ 是参考空间到实际非真空空间的磁等距嵌入。$Y=i\partial_k$，
$$
 Q=b(Y^2+\Lambda^2),\qquad Q_0=b(Y^2+\mathcal B^*R^2\mathcal B),
 \qquad L=J_{\rm int}\mathcal B^*.
$$
$\mathcal B$ 是该稿的质量到长度酉。$L$ 等距且
$$
           \mathbf1_{\Lambda>r}L\mathbf1_{R\le r}=0\qquad(r>0).
$$
用 $Q_0$ 换 (1) 的 $Q$ 得 $S_0$。参考点波 $\psi_0$ 按 $J\psi_0=\psi$ 选取，具体为
$$
        \psi_0(b,k,M)=c_d e^{-b}e^{-k^2/(4b)}
                                   M^{d-1}e^{-M^2/(4b)} .
$$
直接计算有
$$
                        S_0\psi_0=e^{-ds}\psi_0 .                  \tag{5}
$$
横向因子先将 Gaussian 指数中的系数 $1$ 改为 $1+c$，经 $e^{-lbY^2}$ 后变为 $(1+c)/(1+l(1+c))$，振幅乘 $(1+l(1+c))^{-1/2}$。质量因子经 $\mathcal B$、$e^{-lbR^2}$、$\mathcal B^*$ 后系数同样变化，振幅乘 $(1+l(1+c))^{-(d-1/2)}$，由[磁标量 (3)][scalar]。最后两系数都加 $c$。因 $1+l(1+c)=e^s$ 且 $c+(1+c)e^{-s}=1$，得到 (5)。

对任一 $F\in L^2(dR)$、$t>0$，有
$$
 \begin{aligned}
  &\langle LF,e^{-t\Lambda^2}LF\rangle-\langle F,e^{-tR^2}F\rangle\\
  &\hspace{10mm}=\int_0^\infty 2tr e^{-tr^2}
         \|\mathbf1_{\Lambda\le r}L\mathbf1_{R>r}F\|^2dr\ \ge0 .
 \end{aligned}                                                     \tag{6}
$$
小段已经送入 $\Lambda\le r$，大段投影与它正交，积分即得。把 (6) 用在 $e^{-ca}\psi_0$ 的质量波经 $\mathcal B$ 后的输入，$t=lb$。另一横向因子 $e^{-lbY^2}$ 是严格正算子，该波逐 $b$ 是横向和内部的张量积，故
$$
           R_1\ge e^{-ds}.
$$
若等号成立，选上述积分为零的一个 $b>0$。此时 $F$ 为 $R^{d-1}e^{-\gamma R^2}$ 的非零倍数，$\gamma=b/(1+c)>0$。由[长度缩放 (6)][scalar]，对几乎所有 $r>0$，
$$
           \mathbf1_{\Lambda\le1} L \mathbf1_{R>1}
                           [R^{d-1}e^{-\gamma r^2 R^2}]=0 .
$$
连续性给出所有 $r>0$，Laplace 唯一性给整个 $R>1$ 上的消失。再缩放得长度全部谱投影双向交织。按 [Mellin 式 (4) 之后][mellin]及[时间轴等号][axis]得到尺度律。

## 全部迭代的上盖

在 $b>0$ 纤维，$S$ 是以下两者的张量积，
$$
 \begin{split}
      C_b&=e^{-c k^2/(4b)}e^{-lbY^2}e^{-c k^2/(4b)},\\
      D_b&=e^{-c M^2/(4b)}e^{-lb\Lambda^2}e^{-c M^2/(4b)} .
 \end{split}
$$
$C_b$ 有非负对称积分核。由 (5) 的横向计算，严格正的 $e^{-k^2/(4b)}$ 是 $e^{-s/2}$ 的本征函数。以它作 Schur 权，得 $\|C_b\|=e^{-s/2}$。按三个收缩的等号，$D_b$ 的本征值一空间包含于 $M=0$，与 $J_{\rm int}$ 的像正交。故由谱演算及支配收敛，$e^{ns/2}S^n\psi\to0$。若[无零壳][zero]成立，整个翻号奇空间均有此强收敛。

最后以 $\psi$ 的单位谱测度作 Jensen 即得 (2)。若 $\operatorname{supp}\mu$ 内有一枚不服从该尺度律，则 $R_1>e^{-ds}$。由 (4) 后的固定窗逼近可取 $A$ 使 $\Delta^{1/4}A\Omega$ 的 Rayleigh 商仍大于 $\rho>e^{-ds}$。再用 Jensen，得 (3)。$A$ 的选取不依赖 $n$。

## 适用边界

若能在每枚上述固定有界磁窗上将 (3) 的左边上盖为 $e^{-dns+o(n)}$，则得到支撑上的尺度律。单向楔包含已给 (4)，横动量只给 (2) 的半阶上盖。尚未排除半阶与 $d$ 之间的指数。参考分式作用在纵坐标为
$$
               u\longmapsto
           \frac{u\cosh s-\sinh s}{\cosh s-u\sinh s},
$$
它在 $u=-1$ 的导数为 $e^{-2s}$。在真实网中，不能从 $U$ 对单个楔的向内包含直接推出它对靠近 $u=-1$ 的小菱形也按此式压缩。

[weight]: ../../20261211-ising-c4-02-entropy/weight.md
[cap]: ../../20261211-ising-c4-02-entropy/cap.md
[scalar]: ../../20261211-ising-c4-02-entropy/scalar.md
[axis]: ../../20261211-ising-c4-02-entropy/axis.md
[mellin]: ../../20261211-ising-c4-02-entropy/mellin.md
[wedge]: ../../20261211-ising-kac-fold/modular/wedge.md
[zero]: ../../20261211-ising-c4-07-radial-comparison/massless/README.md
