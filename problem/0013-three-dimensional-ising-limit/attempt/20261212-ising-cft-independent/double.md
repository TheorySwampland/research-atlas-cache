# 一份实际演化的两个传递分量

沿用[传递差 (1)–(3)](couple.md)的全部记号，$P=P_T$。$\mathcal T$ 取[只从实际面读取主项 (1)](coordinate.md)在强权 $\mathcal U$ 的表示。下面用独立两份 $\mathcal T$ 传播两个分离支撑，同时用另一份算子传播尚未拆成两份的部分。所有表示都在同一个实际 $P$ 上核对。

## 拆出两块

按[支撑展开 (3)](lift.md)表示一份 $\mathcal A$ 输入。保留 $k=2$ 且两个因子均为首项的部分。写两份 $g^0$ 在输入 $x$ 的均值和中心化余项为 $b_i(y), f_i(x;y)$，$i=1,2$。对每个输出层图样 $y$，乘积减去平稳均值等于
$$
          b_1 f_2+b_2 f_1+(f_1 f_2)_\circ .
$$
前两项分别记为一块。最后一项保留两枚独立函数 $f_1,f_2$，在带 $F(y)$ 的积分中用其张量积代替中心化乘积。先按两输入支撑的左下角 $u,v$ 把它们各自移回原点，记录 $r=v-u$，共同平移 $u$ 留给输出。这定义了 $C_r$。所有未拆出的项及上述两份线性部分并为 $A$，仍在弱权上。设 $K$ 为共同平移的 Fourier 变量，则在某个 $\zeta>0$ 下，
$$
  \begin{split}
          A(K)&=A_c(K)+A_s(K),\qquad
            \|A_s(K)\|\le e^{-(3m-\xi)T},\\
          &\sum_r e^{\zeta |r|_1}
                       \|C_r(K)\|_{\mathcal A\to\mathcal D}
                                             \le C_T,
  \end{split}                                                       \tag{1}
$$
在 $|\operatorname{Im}K|_\infty<\zeta$ 一致，$A_c$ 及每份 $C_r$ 是紧算子。各项算子范数全纯，紧项均可局部一致作有限秩逼近。

确实，$A_s$ 收全部 $k\ge3$ 和全部含足迹尾部的项，由[直和 (5)](lift.md)并留常数余量。$A_c$ 剩下 $k=1$ 的首项及两份线性部分，单输出支撑边长 $O(L)$，按[紧性证明](lift.md#单块及相近两块给紧算子)即可。对 $C_r$，每个内因子的 $4a,b$ 权至多 $e^{O(aL+b L^2)}$，且 $|u|_1+|r|_1\le2D(S)+2L$，因此取 $2\zeta<a/2$，仍余输入跨度的指数。固定输入支撑时，$y\mapsto f_i(\cdot;y)$ 是可分 $L^4$ 中的有界强可测函数，射影积中可以作 Bochner 积分。以简单函数在 $y$ 的 $L^{4/3}$ 中逼近该张量乘积，算子范数误差由 Hölder 控制，故为紧。先截输入跨度，剩下只需有限份这样的逼近。大跨度时直接按[足迹上盖](footprint.md)及 $n^2$ 个有序选择计数即可，得 (1)。

## 实际像与卷积

暂在每个实 $K$ 取两份记录空间
$$
                  \mathcal A\oplus
          \ell^1_\zeta(\mathbb Z^2;\mathcal D),\qquad
         \|d\|_{\ell^1_\zeta}=\sum_r e^{\zeta |r|_1}\|d_r\|.
$$
$\zeta$ 可再缩小。第二份的实际像为
$$
                 \sum_r \Phi_K J_r d_r .
$$
它到 $\mathscr H_K$ 有界，因为[纤维 (1) 后](fiber.md)的固定支撑范数上盖至多损失 $(1+D_*+|r|_1)^C$，且 $J_r$ 在实际二次均方只花两份四次均方。弱权第一份的实际像仍为 $\Phi_K$。记总像为 $\Psi_K$。

在第二份上做两份独立传递，分别用 $\mathcal T$。若相对初始支撑各有位移 $i,j$，输出的相对指标为 $r+j-i$，共同位移 $i$ 给相位 $e^{iK\cdot i}$。此为卷积算子 $D_K$。由[小复域位移估计 (2)](lift.md)及[主项表示](coordinate.md)，对 $\zeta$ 充分小，在上述空间有界。这里用的是各支撑**先按位移取模求和**的列界，故对 $\ell^1$ 直和与射影积均可用。以
$\widehat d(q)=\sum_r e^{iq\cdot r}d_r$
变换相对指标，得到乘子
$$
                    D(K,q)=\mathcal T(K-q)\otimes\mathcal T(q).
 \tag{2}
$$
相对动量的积分以下记为 $d\bar q=d^2q/(2\pi)^2$。写
$$
 \begin{gathered}
     C(K,q)=\sum_r e^{iq\cdot r} C_r(K),\qquad
     B(K,q)=\sum_r e^{-iq\cdot r} B_r(K),\\
     I_h(K,q)=\sum_r e^{-iq\cdot r} I_{h,r}(K),\qquad
     H_h(K) f=(h,f)_K .
 \end{gathered}
$$
各式在共同小复域算子范数全纯。$H_h(K)$ 中 $h$ 仍为固定有界支撑 $L^2$ 函数，按[同层上盖](history.md#还会用到的同层估计)与原输入跨度权即得。令 $B_K d=\sum_r B_r(K)d_r,\ C_K f=(C_r(K)f)_r$。则
$$
          \boxed{\qquad
           \Psi_K\begin{pmatrix} A(K)&B_K\\ C_K&D_K\end{pmatrix}
                        =P_K\Psi_K .
                          \qquad}
 \tag{3}
$$
第一列来自上节的实际展开。第二列用[差值 (1)](couple.md)，两份独立传递求和以后各自是 $P$ 的像，乘法从 $L^4\times L^4$ 到 $L^2$ 连续。先在原面上对两份有限支撑验证，平移求和绝对收敛，传给 (1) 型纤维配对，再用稠密延拓。这里不要求 $J_r$ 本身在相同弱权上有界，也不要求直和表示的谱没有多余分量。

## 消去独立两份

对 $z$ 近零、实 $K$，每个 $f\in\mathcal A$ 与上述 $h$ 有
$$
 \boxed{\begin{aligned}
   &\langle\Phi_K h,(1-zP_K)^{-1}\Phi_K f\rangle\\
      &\quad=\left[ H_h(K)+z\int I_h(K,q)
                             (1-zD(K,q))^{-1} C(K,q)\,d\bar q\right]
                                  M(z,K)^{-1} f ,\\
   &M(z,K)=1-z A(K)-z^2\int B(K,q)
                           (1-zD(K,q))^{-1} C(K,q)\,d\bar q .
 \end{aligned}}
 \tag{4}
$$
其中 $\Phi_K h$ 表 (1) 型纤维像，即使 $h$ 仅平方可积。先取 $z$ 使 (3) 的矩阵有收敛 Neumann 级数，消去第二行。卷积由 (2) 逐项 Fourier 变换，再反变换作配对即得 (4)。之后延拓只对右侧的普通环积分作。没有先主张带指数权的相对序列空间中 $1-zD_K$ 一直到真实阈值都可逆。
