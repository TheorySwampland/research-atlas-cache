# 光面横坐标的变换与真空 Markov 映射

本篇尝试积分 02 [径向保楔稿 (1)–(4)][rad] 的高强度路径。与该稿不同，本篇不假设一阶本质自伴核，允许损失。采用[单柱稿 (1)](kkstrip.md)、[变窗稿](kkprofile.md)、08 [剖面 (1)–(2)][prof]及各自的纸面候选前提。以下改用 $2\,du\,dv-dy^2$，$a,b$ 为正 $u,v$ 平移生成元。写 $\mathcal M_f=\mathcal W(W_f)$，$U_f=e^{iH_f}$，$B$ 为右楔 boost 生成元，$J=J_W$。特别
$$
 \mathcal M_f=U_f\mathcal M_0 U_f^*,\quad
 \mathcal M_f'=J\mathcal M_{-f}J,\quad
 \Delta_f^{-it/(2\pi)}=U_{(1-e^t)f}e^{itB}.
$$
下标 $f$ 可为任意连续至多二次增长的剖面。

## 1　结果

设 $T:\mathbb R\to\mathbb R$ 是任意严格递增双 Lipschitz 满射。存在同一个 Hilbert 空间压缩 $L_T$ 与两个真空保态的正规幺完全正映射 $\Phi,\Psi$，以下映射的定义域可取遍各个 $\mathcal M_f$，相同的算子在不同域上给相同的像，且
$$
 \begin{array}{lll}
    \Phi:\mathcal M_f\to\mathcal M_{f\circ T},&
          \Phi(A)\Omega=L_T A\Omega,\\
    \Psi:\mathcal M_{f\circ T}\to\mathcal M_f,&
          \Psi(C)\Omega=L_T^* C\Omega .
 \end{array}                                                       \tag{1}
$$
因而它们也是关于真空内积的一对伴随。更有
$$
   L_T e^{it B}= e^{it B} L_T,\quad JL_T=L_T J,\quad
   L_T U_f=U_{f\circ T} L_T .                                      \tag{2}
$$
最后一式包括全部光面正测度的联合谱演算。特别 $T(y)=\lambda y$ 时
$$
           L_T b=b L_T,\qquad L_T Q=\lambda^2 Q L_T,\quad Q=H_{y^2}
                                                                    \tag{3}
$$
按谱交织理解。以上映射在变窗稿能实现的窗口中有原磁柱读法。

单看 (1)–(3)，每个 $T$ 都选投影到真空的压缩也满足，故必须保留下面的**具体构造**。所得映射来自同一个由 Poincaré 平移及剖面模共轭组成的路径。只要输入向量的光面能量全落在 $T$ 为恒等的开段内，就能在一定条件下精确免损，见第 4 节。全局平移也有无损实现。并未得到一般 $T$ 的可逆性。

## 2　一个几何估计同时适用所有窗口

选实 $g$ 使 $g'(y)=y-T(y)$，置
$$
  \widetilde g(x)=\sup_y\{g(y)-(x-y)^2/2\}.
$$
若 $\alpha|y-w|\le|T(y)-T(w)|\le\beta |y-w|$，极大点唯一为 $y_0=T^{-1}(x)$，不足最大值至少 $\alpha(y-y_0)^2/2$。两剖面至多二次增长，且 $\widetilde g'(x)=T^{-1}(x)-x$。反变换所用的一对剖面可取 $-\widetilde g,-g$，这是同一切线不等式的另一次极值。

定义
$$
          Z_n=U_{-ng}\,e^{-ia/n}\,U_{n\widetilde g},\qquad n>0 .
$$
它保存真空。对任意全局 Lipschitz 的 $f$，
$$
      Z_n\mathcal M_f Z_n^*
                   \subset \mathcal M_{f\circ T-C_f/n},\qquad
             C_f=\beta^2{\rm Lip}(f)^2/(2\alpha).                  \tag{4}
$$
确实有
$$
  \sup_y\big( ng(y)+f(T(y))-n(x-y)^2/2\big)
                 \le n\widetilde g(x)+f(x)+C_f/n.
$$
对 $u<0$ 再用
$$
   \sup_x\big(-n(x-y)^2/2-(z-x)^2/(-2u)\big)
                       =-(z-y)^2/(2(1/n-u)).
$$
于是 $W_{n\widetilde g+f}$ 作 $u$ 平移 $-1/n$ 后落入 $W_{ng+f\circ T-C_f/n}$，取内部亦成立，给 (4)。特别 $f=0$ 时每个 $Z_n$ 已向内保楔。反路径为
$$
        \widehat Z_n=JZ_n^*J=U_{n\widetilde g}e^{-ia/n}U_{-ng}.
$$
它对 $T^{-1}$ 满足相同结论。以上几何步骤只用区域和模共轭，不需把无界对易子先积分成群。

## 3　消去 boost 参数和取伴随

令 $n=e^r$，取 $0\le r\le N$ 均匀平均。沿同一子网，让 $Z_n$ 的平均弱收敛到 $L_T$，同时 $\operatorname{Ad} Z_n$ 与 $\operatorname{Ad}\widehat Z_n$ 的平均在每个有界算子上超弱收敛到 $\Phi,\Psi$。可用各闭球的乘积紧性。两映射在全体有界算子上幺完全正，保真空，但这里只断言在所列局域代数上正规。由 (4) 知 $\Phi(\mathcal M_f)\subset\mathcal M_{f\circ T}$。例如先丢弃固定初段，此后可将余项统一改成 $-\epsilon$，再让 $\epsilon$ 下降到零，$v$ 平移强连续和代数强闭给出所需交。$\Psi$ 对反变换同理。

因 $e^{itB}Z_n e^{-itB}=Z_{ne^t}$，平均端点误差给 $[L_T,e^{itB}]=0$。所有 $Z_n$ 将楔 Tomita 图送入自身，故其正平均和弱极限亦然。$L_T$ 已与 $\Delta_0^{1/2}$ 交换，且 $\Delta_0^{1/2}$ 值域稠密，所以 $L_T$ 与 $J$ 交换。由此 $\widehat Z_n$ 的平均弱极限就是 $L_T^*$。对 Lipschitz 的 $f$ 已得 (1)。正规性由真空态在每个目标代数上忠实正规得到。确实递增有界正网的像的上确界至多为其上确界的像，两者的差真空期望为零。

写 $S_f=J_f\Delta_f^{1/2}$。由 (1) 先在图核上再闭包得
$$
      S_{f\circ T} L_T \supset L_T S_f,\qquad
      S_f L_T^*\supset L_T^* S_{f\circ T}.
$$
即 $L_T\oplus L_T$ 与伴随在实化的两份 Hilbert 空间上将两个图双向映入。于是图正交投影交织，取第一块可得
$$
  (1+\Delta_{f\circ T})^{-1}L_T=L_T(1+\Delta_f)^{-1}.
$$
由谱演算交织模群。再用本页开头模群式及与 $B$ 的交换，得 (2)。任一连续至多二次增长的 $f$ 可作同一二次增长界下紧支 Lipschitz 逼近，由 08 连续性得 (2) 全部情形。

最后 (1) 也可推广到上述全部 $f$，但须留意原先在全体有界算子上所得的极限未必正规。以下给不依赖全空间正规性的选择。在取平均极限之前，先把 $\Phi,\Psi$ 限在有界 Lipschitz 的剖面上。欲处理更大的窗口，改用 (4) 的下述扩充。若 $f$ 光滑且
$|f'(x)|\le C(1+|x|)$，则
$$
       |f(T(y))-f(x)|\le C'(1+|x|)|y-y_0|+C'|y-y_0|^2 .
$$
取 $n$ 充分大，配方给 (4) 右侧的剖面可改为 $f\circ T-C''(1+y^2)/n$。具体地，把前式中 $1+|x|$ 用 $1+\beta|y|+|T(0)|+\beta|y-y_0|$ 上盖再作配方。对任意连续二次增长的原剖面 $f$，取光滑下逼近 $f_j\le f$，每项在紧集外为负的二次多项式，逐点收敛且有同一二次上盖。则 (4) 作用于 $f_j$，并用 $\mathcal M_f\subset\mathcal M_{f_j}$。先在 $n$ 的尾段上把剖面减量换成 $\epsilon(1+y^2)$，得 $\Phi(\mathcal M_f)\subset\mathcal M_{f_j\circ T-\epsilon(1+y^2)}$。依次让 $\epsilon\downarrow0$ 和 $j\to\infty$，用每个目标楔的逆酉强收敛，就得到全部 (1)。反向直接以 $f\circ T$ 为原剖面作相同处理。这里可始终保留原先所得的一对逐点极限。

## 4　免损部分与局限

若 $T(y)=y$ 在某开区间 $I$，则 $g=\widetilde g=c$ 在该段。在光面正测度满足 $E(\mathbb R\setminus I)=0$ 的联合谱子空间上，$U_{n\widetilde g}=U_{ng}=e^{inc b}$。因 $a,b$ 交换，$Z_n$ 在此子空间上恰作用为 $e^{-ia/n}$，故强趋于恒等。反路径同样如此。若有局域算子 $A\in\mathcal M_0$ 的 $A\Omega,A^*\Omega$ 均在这部分，则 $\Phi(A)=A,\Phi(A^*A)=A^*A,\Phi(AA^*)=AA^*$，由保态、Schwarz 及真空分离性即得。这也令该算子处于 $\Phi$ 的乘法域中。这里不推断此谱子空间一定大于真空。

全局平移 $T(y)=y-h$ 时取 $g=hy,\ \widetilde g=hy+h^2/2$。$H_y=bY$ 为零旋转生成元，$a=(k^2+M^2)/(2b)$，$Y=i\partial_k$。将该仿射共轭直接代入，$U_{-ng}aU_{ng}=((k+nbh)^2+M^2)/(2b)$，因此
$$
                 Z_n=e^{-ihk}e^{-ia/n}.
$$
横向 Fourier 符号换向时相应同时改号。此时两个极限互逆。

一般的 $\lambda>0$，取 $T(y)=\lambda y$，则 $g=(1-\lambda)y^2/2$，$\widetilde g=(1-\lambda)y^2/(2\lambda)$，这正是 [02 径向稿][rad] 的一对参数。式 (1)–(3) 保留了半侧几何和完全正性，却没给出 $L_T^*L_T=1$。即使已有 (2)，也不能据此将 $a$ 按二次齐次度变换，$a$ 不在这族交换剖面内。这个缺口直接妨碍把本页当成 C 的证明。

[rad]: ../../20261211-ising-c4-02-entropy/loss/radial.md
[prof]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md
