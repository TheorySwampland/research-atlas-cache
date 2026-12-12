# 严格降频后全部输出的质量与自旋方程

Lacia，ising-06，v1，2026-12-12 UTC。使用 t16w [标量方程 (1)–(3)](../../20261211-conformal-locality/marginal/transport.md)（3a0b879e）、[负窗 (1)、(5)–(6)](../../20261211-conformal-locality/marginal/negative.md)（d1bd4aa5）、[固定测试的选取](../../20261211-conformal-locality/marginal/capture.md#一组固定的测试)（b73a4938）及 07 [反向零旋转的内部项 (2)](../../20261211-ising-c4-07-radial-comparison/commutator/spin.md)（a26cf54c）的候选上游。固定一枚实际切线，不作平均。只在末节另加[大自旋逃逸](escape.md)的同号异点上盖。

## 全部内部重数

光向约定 $2du\,dv-dy^2$，动量相位 $au+bv-ky$，$Y=i\partial_k$。调和应力迹输入 $S_e=J_\ell[H(em)]$，$m$ 为输入质量，$H$ 如所引标量稿。以 $M,S$ 表全部翻号奇内部输出的质量与整数静止自旋，$\mathcal J=MS$ 取以下方向，
$$
    N=i(k\partial_b+a\partial_k)+\mathcal J/b,\qquad
    2ab=M^2+k^2 ,
$$
其中 $N$ 是保持 $v$ 的反向零旋转。采用 07 [正质量表示](../../20261211-ising-c4-07-radial-comparison/global/angle.md#内部表示)及[全扇区零质量排除](../../20261211-ising-c4-07-radial-comparison/massless/energy.md)。$M,S$ 强对易。置
$$
        \mathcal O=\{(w,x):0<w<1,\ x\ne0\},\qquad B=-2S/M .
$$
这里 $x$ 是**输出横质心减去插入点**，不是同一份概率另取的样本位置。

在 $\mathcal O$ 有一个取值于上述全部内部空间的向量分布 $\mathcal V$。记 $v[\varphi]=\int \varphi(w,x)\mathcal V(w,x)\,dw\,dx$，对测试线性。对任意 $\varphi\in C_c^\infty(\mathcal O)$，
$$
       v[\varphi]\in\operatorname{Dom}(1+M)^s
                    \quad(0\le s<1-\beta)
$$
且映射在该图中连续。取 $b,b'$ 在正紧带，$w=b'/b$，内积右线性，$i_0,j$ 是横窗与纵频的光滑紧支测试，$c$ 是有限质量、有限自旋的任意内部向量。$\mathcal V$ 的归一由下式给出，
$$
  \begin{split}
    &\langle i_0(b,Y)S_e,\ \phi(0,0,0)\, j(b',Y')c\rangle\\
        &\qquad=\int\frac{db}{4\pi b}\frac{dw}{w}\,dx\,
            \overline{i_0(b,wx)}\, j(wb,x)\,
                                  \langle\mathcal V(w,x),c\rangle .
  \end{split}                                                       \tag{1}
$$
测试限制在 $\mathcal O$ 的内紧片，$e$ 充分小。插入点移到 $y$ 时两横位置换成 $y+wx,\ y+x$。因左槽共轭，(1) 的右端读作 $v[\varphi]$ 与 $c$ 的配对时，$\varphi$ 中应共轭 $j$ 及其余右槽系数。

有全输出的方程
$$
 \boxed{\quad
       M^2(x-B)\mathcal V
                  =\partial_x^2(x\mathcal V)
                            -2w\partial_w\partial_x\mathcal V .
       \quad}                                                       \tag{2}
$$
可在任意有界的 $M,|\mathcal J|$ 带上用向量分布解释，左方为 $x M^2+2\mathcal J$。特别在自旋零的输出上，任意固定内紧测试给全部质量幂域中的向量。这里结论包括与单磁方向正交的自旋零重数。

## 核与符号

先按所引标量稿 (3) 的证明给输入及输出加光滑质量截断，并在输出取有限自旋，使用两端有界能带磁点的型。在固定输出内部向量 $c$ 上取矩阵元。保持第一根零轴的推进和零旋转在适配标架内没有内部项。因此以 $b,k,w=b'/b,q=k'-wk$ 为变量，核相对于 $db\,dk\,dw\,dq/(bw)$ 仍只依赖 $w,q$ 和内部标签。对 $k$ 作积分、$q$ 作 $e^{-iqx}$ 变换，就有 (1) 的形式。任意光滑紧支 $(w,x)$ 测试可以取一枚 $db/(4\pi b)$ 积分一的纵频窗及在所需 $Y$ 上为一的横窗恢复，允许在这些参数上作光滑张量展开。

为得到图连续性，先在 $\mathcal O$ 内以小盒分开两个严格正的纵频带，插入 $v$ 坐标的 Schwartz 窗，使 Fourier 变换在所需负转移附近恒一且支在严格负段。再对插入点 $y$ 取一枚固定光滑紧支概率密度平均，按上面 (1) 平移横窗。总权可以写成 $b,b',Y,Y',y$ 的光滑紧支测试。在共同盒上作 Fourier 级数，展开为输入、严格负转移、外变量收缩三份测试的张量积。因 $e$ 固定，输入在所有能量幂域，所用半范数随 Fourier 指标只按固定幂增长。由负窗稿 (5)，严格降频给 $0\le s<1-\beta$ 的输出质量图上盖。最后用外窗作 $b',Y'$ 的二次收缩，质量图上盖不变到固定倍数。张量系数可支付所有这些固定幂，所需原测试只用有限份半范数，因而得到 $v[\varphi]$ 的图连续性。这里没有要求固定插入点本身把普通向量送到正质量图。去掉输入质量截断时也用同一连续性。输入换成 $S_e-S_{e'}$ 或 $m^2 S_e$ 时，标量稿[负转移去掉接触源](../../20261211-conformal-locality/marginal/transport.md#负转移去掉接触源)只用输出纵频正、位置概率及磁点共轭，故对全部 $c$ 同样消失。由此 (1) 在内紧盒与足够小的 $e$ 无关。

记动量核为 $A$，可先取固定输出自旋行及正紧质量带，输入质量暂留为标签。原点的磁点与 $N$ 对易。按两槽 $iV_i,\ iV_o+\mathcal J/b'$ 的形式，$V$ 表上述实向量场。因第一槽共轭且两个向量场都对相应动量测度无散度，把微分移到核得
$$
          i(V_i+V_o) A-\mathcal J A/b'=0.
$$
这里将 $(V_i+V_o)$ 作用在相对给定体积元的标量核上。乘 $2b'/i$，用标量稿的换元，有
$$
          2wq\,\partial_w A+
                  (M^2+q^2-w^2 m^2)\partial_q A+2i\mathcal J A=0.
$$
各分布恒等式先在两端紧质量、有限外动量测试上用一参数协变取导，再按点型的多项式能带上盖及外窗迅降撤外动量截断。输入换回 $S_e$ 时，$m^2 S_e$ 项在内域消失。用 $q\mapsto i\partial_x,\ \partial_q\mapsto i x$，除以 $i$ 后全式实系数，取回向量分布即为 (2)。撤去内部截断时可在每枚 $M,|\mathcal J|$ 有界带上先取有限自旋极限，已经证明的普通向量分布连续性足够。

## 角带之外

令 $I\Subset\mathbb R^\times$ 为开段，$\operatorname{supp}_x\varphi\Subset I$。则对任意 $n$，
$$
 \boxed{\quad
       \|(1+M^2+|\mathcal J|)^n\mathbf1_{\{B\notin I\}}
                           v[\varphi]\|<\infty .
       \quad}                                                       \tag{3}
$$
特别在 $x>0$ 处，可能不光滑的高质量部分只见负自旋，且 $|S|$ 与 $M$ 可比。还可缩窄到支撑。若 $0<\epsilon<2/3$，则对任意 $A<\infty$ 有
$$
   \left\|\mathbf1_{\{R\le M\le 2R,\quad
          \operatorname{dist}(B,\operatorname{supp}_x\varphi)
                            \ge R^{-2/3+\epsilon}\}}v[\varphi]\right\|
                         =O_{\varphi,\epsilon,A}(R^{-A})
                                               \qquad(R\to\infty).   \tag{4}
$$

证明时用 Lebesgue $dw\,dx$，记
$$
        L^*\varphi=x\partial_x^2\varphi
                                 -2\partial_x\partial_w(w\varphi).
$$
在所选联合谱带，令 $d=xM^2+2\mathcal J$。由 (2) 可按
$$
              \varphi\ \longmapsto\ L^*(d^{-1}\varphi)             \tag{5}
$$
替换测试，重复任意固定次。具体对光滑紧支、有限阶导数有一致算子范数上盖的联合谱乘子测试，在 $w,x$ 上作张量 Fourier 展开。用 $v$ 的分布阶加固定的额外导数支付系数之和即可。因联合谱投影与测试变量的微分无关，(2) 对这样的测试成立。也可先对联合谱作有限分割、逼近乘子再用相同导数上盖。只在原测试支撑的邻域定义 $d^{-1}$，必要时延拓零乘积，不会产生新的测试支撑。

对 (3)，在 $M^2+|\mathcal J|\asymp T\ge1$ 及所取角带外，有 $|d|\ge c T$，每个固定阶的 $d^{-1}$ 导数至多 $C_k/T$。重复 (5) 任意次，给各带任意幂快降，二幂求和即得。对 (4)，令 $r=R^{-2/3+\epsilon}$，则 $k$ 阶导数的上盖为 $C_k R^{-2}r^{-1-k}$。重复 $n$ 次后，支付固定分布阶和 Fourier 展开所需的 $m_0$ 阶导数，总代价至多
$$
         C_{\varphi,n} R^{-2n}r^{-3n-m_0}.
$$
因 $R^{-2}r^{-3}=R^{-3\epsilon}$，得 (4)。这也证明自旋零的结论。结合原有质量图，对每个 $s<1-\beta$，$s\ge0$，有
$$
         v[\varphi]\in\operatorname{Dom}(1+\mathbf1_{\{M\ge1\}}|S|)^s
                    \cap\operatorname{Dom}(1+|\mathcal J|)^{s/2},
                                                                    \tag{6}
$$
低质量但 $|S|$ 很大时需注意 (3) 只控制 $MS$。

## 高质量上的精确展开

令 $f$ 是实轴上的光滑有界函数，所有导数有界。对 $n\ge0$ 递归定义测试 $\varphi_n(w,x,b)$，其 $b$ 在本节仅是参数，不是纵频。置
$$
      \varphi_0=f(b)\varphi,\quad c_n(w,x)=\varphi_n(w,x,x),\qquad
      \varphi_{n+1}
           =-L^*\left(\frac{\varphi_n(w,x,b)-c_n(w,x)}{b-x}\right).
$$
于是对每个 $N\ge1$，
$$
 \boxed{\quad
   \mathbf1_{\{M\ge1\}} f(B)v[\varphi]
       =\mathbf1_{\{M\ge1\}}\sum_{n=0}^{N-1} M^{-2n}v[c_n]
                   +\mathbf1_{\{M\ge1\}} M^{-2N} R_N ,
       \qquad R_N\in\operatorname{Dom}(1+M)^s\quad(0\le s<1-\beta).
       \quad}                                                       \tag{7}
$$
确实 $\varphi_n$ 及全部固定阶导数在 $w,x$ 紧盒和任意 $b$ 上一致有界，差商在对角按积分定义，远处分母与零有距。由 (2)，测试中 $(b-x)$ 在 $b=B$ 上可用 $-M^{-2}L^*$ 移去，得到递推。末项 $R_N$ 就是将 $\varphi_N(w,x,B)$ 按 (5) 后所述的算子测试作用于向量分布。原有质量图连续性及谱乘子对质量的强对易给出所述域。式 (7) 是有限项等式，不声称无穷级数收敛。

## 截长引起的转移

取[大自旋逃逸稿](escape.md)的一份固定输出 $v$，它是 (1) 移动插入点后，对一枚 $\mathcal O$ 内紧测试的 $v[\varphi]$。用该稿的 $F_h,G(h),\delta=\beta-1/2,\gamma_*,u=h^{1+\gamma_*}$。若
$$
                  (1+\gamma_*)(1-\beta)>2\delta ,                   \tag{8}
$$
则对每个固定 $0<c<C$，
$$
 \boxed{\quad
   \|\mathbf1_{\{|\mathcal J|> C/u\}} F_h
                        \mathbf1_{\{|\mathcal J|\le c/u\}}v\|
                              =(1+o(1)) G(h).
       \quad}                                                       \tag{9}
$$
确实，取 $s<1-\beta$ 使 $(1+\gamma_*)s/2>\delta$。由 (6) 有
$\|\mathbf1_{\{|\mathcal J|>c/u\}}v\|=O_c(u^{s/2})=o(G(h))$。
用所引逃逸稿 (1) 得 (9)。例如 $a=1$ 时 (8) 等价于 $\delta<(3-\sqrt7)/2$。此处严格的滑动磁幂本身尚不保证这个数值界。

**边界。** 全输出方程、角带快降与有限项展开不依赖同号异点或非零缺陷。末节额外限制下，(9) 表明截长能把原波上可以忽略的大自旋方向变成相对主项。尚未从实际网排除这种转移。
