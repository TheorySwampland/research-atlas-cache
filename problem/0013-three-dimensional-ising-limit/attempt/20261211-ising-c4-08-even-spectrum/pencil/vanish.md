# 用位置纯奇异性消去五分之六阶系数

本端 Lacia。采用[横频壳 (1)–(5)](shell.md)、[低纵向动量应力波 (1)–(3)](soft.md)、[位置纯奇异性 (1)](../normal/singular.md)及其上游。后者只用了横频壳的有界版本。以下在位置纯奇异性和速度等号成立的同一扇区工作，包括居中的翻号偶扇区。固定实际切线的有限中心窗，采用横频壳的原点推进 Gaussian 测试 $x$ 及有限复张成。

## 结论

对固定 $g\in C_c^\infty(\mathbb R)$，
$$
 \boxed{\quad
    \sup_{p\in\mathbb R}
         \frac{A^{5/6}}{1+p^2}
           \|\mathbf1_{\{A\le a\le2A\}} H_{e^{ipy}g} x\|
                                    \longrightarrow0 .
      \quad}                                                       \tag{1}
$$
特别固定光滑紧剖面有壳界 $o(A^{-5/6})$。对 $z=\mathbf1_{\{b\in I\}}x$，其中 $I$ 为正紧带，$K_*=\sqrt{2ab}$，任一 $d>0$ 满足
$$
       \lim_{p\to+\infty} p^{-1}
           \|\mathbf1_{\{K_*>d p^{3/2}\}}K_*G_{e^{ipy}g}z\|=0 .
                                                                    \tag{2}
$$
这比[横频壳 (5)](shell.md#质量和位置的读数)多了固定倍率处的消失。这里尚无额外固定正幂。

## 移回真空波的频差

记 $A=P^3,\delta=P^{-3}$。为便于取极限，用[横频壳](shell.md#一致的二阶导数上盖)选取的 $\varphi=\chi\widehat\lambda$，支在 $s>0$ 的紧带，在 $[1,2]$ 离零。令
$$
 \begin{aligned}
      L_{P,q}(g)&=-\frac{\sqrt P}{q^2}\varphi(a/P^3)
                                           H_{e^{iqPy}g}\quad(q\ne0),\\
      v_{P,q}(g)&=P^{1/4} e^{-iqPZ}W_\delta(e^{iqPy}g)
                                                  \quad(q\in\mathbb R),
                  \qquad Z=N/a .
 \end{aligned}
$$
在本节 $q$ 可为任一趋于非零有限极限的实列。则
$$
      e^{-iqPZ}L_{P,q}(g)x=R_x v_{P,q}(g)+o(1).
                                                                    \tag{3}
$$
确实在[横频壳 (2)](shell.md#先在外端截断法向能量)中使用
$$
       f=e^{iqPy}\left(-\frac{g}{(qP)^2}
                                  -\frac{2i g'}{(qP)^3}\right).
$$
第二项在 $P^{5/2}\varphi(a/P^3)H_f x$ 中为 $O(P^{-1/2})$，而 $f''=e^{iqPy}g+O_{L^2}(P^{-2})$。因 $\|W_\delta\|_{2\to\mathcal H}\le C P^{3/4}$，后者的误差乘 $P^{1/4}$ 仍趋零。横频壳 (2) 自身余项乘 $P^{1/4}$ 为 $O(P^{-1/2})$。再用该稿 (3) 证明中的换位部分，将 $e^{-iqPZ}$ 移过 $R_x$。具体地 $M<1$ 的真空范数至多 $C\delta^{1/4}\|g\|_2$，余下的换位代价至多
$$
     C_x\delta^{3/4}(1+|q|P)(\|g\|_2+\|yg\|_2)
$$
再乘 $P^{1/4}$，亦趋零。这里 $\|y e^{iqPy}g\|_2=\|yg\|_2$，移频方向的正负不影响估计。以上对每一份固定的有限测试表示逐项相加即可。式 (3) 同样允许 $g$ 随 $P$ 在共同紧支上光滑收敛。

下一步只对真空波取差。若 $q,r$ 可随 $P$ 变化，分别趋于有限 $q_0,r_0$，这里允许零，则
$$
 \boxed{\quad
        \limsup\|R_x(v_{P,q}(g)-v_{P,r}(g))\|
                    \le C_\varphi \sqrt{|q_0-r_0|}
                                      \|x\|\|g\|_2 .
     \quad}                                                        \tag{4}
$$
此处 $x$ 取同一右楔测试的有限复张成，$R_x$ 为两份有界代表的差，两个代表在真空上的值均为 $x$。反楔张成另行同样使用。特别是右边常数不依赖有界代表的算子范数。

证明 (4)。以 $\alpha=a/P^3,\ m=M/P$。依照[横频壳 (3)](shell.md#真空波的一致平移模)的系数 $Q_\delta$，两波之差在范数中为
$$
      P^{-1/2}\widehat g(k)\,F(\alpha,m)+o(1),
$$
其中忽略共同 Fourier 常数，
$$
 \begin{aligned}
     F(\alpha,m)
        &=c_\theta\chi(\alpha)\alpha\widehat\rho(\alpha)
                                      [Q(m,q_0)-Q(m,r_0)],\\
            Q(m,q)&=\frac{m^2 U+m q V+q^2 W}{m^2+q^2}.
 \end{aligned}
$$
这里 $\rho$ 是法向原函数窗，$U,V,W$ 是应力的三列固定系数。因为 $e^{-iqPZ}$ 将 $k$ 换成 $k+qP$，对应的 $b$ 为 $(m^2+(k/P+q)^2)/(2P\alpha)$。对每个固定 $m>0$，有 $\delta b\to0$、$b/\delta\to\infty$，所以纵向因子 $m_\delta(b)$ 由阶跃的一次分部趋于同一常数 $c_\theta$。对差的上盖用 $C\min(1,|q-r|/m)$，按[低纵向动量稿](soft.md#换到应力波的单位)的有限窗 $dm$ 上盖及 $|\widehat g(k)|^2$ 作支配收敛。极限系数满足同一差分上盖，取 $|q_0-r_0|$。分别对两楔代表用该稿 (3)，得到 (4)。如果 $g$ 随 $P$ 在共同紧支上光滑收敛，右边改用极限函数，证明相同。

## 不作移频时的能量与对易

现在取 $q\to q_0\ne0$。保留**未乘** $e^{-iqPZ}$ 的 $L_{P,q}(g)$。在 $b>0$ 处记 $\nu$ 为完整位置的谱概率，所以 $G_h=\nu(h)$。令
$$
          \mathcal D=\operatorname{Dom}((1+b)\sqrt{1+a}).
$$
对 $w\in\mathcal D$ 有
$$
 \begin{aligned}
    \limsup\|L_{P,q}(g)w\|
            &\le \frac{C_\varphi}{|q_0|}
                              \|\sqrt{b G_{|g|^2}}\,w\| ,          \tag{5}\\
    \limsup\|L_{P,q}(g)w\|
            &\le C_\varphi\sqrt{|q_0-r|}\,\|g\|_2\|w\|
                   +\frac{C_\varphi}{r}
                      \|\sqrt{b G_{|g|^2}}\,w\|
                                      \qquad(r>0).                  \tag{6}
 \end{aligned}
$$
式 (6) 的 $r$ 为固定数，可任意大。先解释 (5)。由速度等号及有界乘子的型演算，对实剖面 $h$，
$$
          \|\sqrt a H_h w\|
             \le C\left(\|h\|_\infty\|b\sqrt a w\|
                              +\|\sqrt{bG_{(h')^2}}\,w\|\right).
                                                                    \tag{7}
$$
确实逐 $b$ 对 $G_h$ 和 $(4\|h\|_\infty^2-G_h^2)^{1/2}$ 用 $K_*^2$ 能量和式，第二个标量函数在所需区间的导数模小于一，故两份二重对易子之和至多 $2G_{(h')^2}$。链式见[短集合稿](../../20261211-ising-c4-03-even-channel/segment/small.md#短集合)，或用[质量二次式 (1)](../../20261211-ising-c4-02-entropy/metric.md#输入与结论)的光滑演算。常数平方项付 $4\|h\|_\infty^2\|K_*w\|^2$，先对质量算子域的向量展开，再由图稠密扩张。复剖面取实虚部，导数平方换成模方。代 $h=e^{iqPy}g$，且 $\|\varphi(a/P^3)v\|\le C_\varphi P^{-3/2}\|\sqrt a v\|$，得 (5)。并有从 $\mathcal D$ 的图范数到 Hilbert 范数的一致有界性。

式 (6) 对右楔 Gaussian 族的有限张成由 (3)、(4)、(5) 对 $q,r$ 两次应用和三角不等式立即得到。此族在 $\mathcal D$ 的图中稠密。具体地，先以任意小支撑平移卷积逼近图向量。固定卷积后它从 Hilbert 空间有界到每个固定平移图，故可在卷积以前用稍缩右楔里的紧局域有界真空向量作 Hilbert 逼近，缩楔余量取大于该卷积半径。这里用楔循环性和内菱形生成。再作足够窄的 Poincaré 卷积以及推进 Gaussian，均在平移光滑向量上给图逼近。因而由 (5) 应用于差，或由刚得的一致图有界性，把 (6) 传到 $\mathcal D$。在指定翻号扇区作逼近时，先取同奇偶的投影即可。

另固定 $D>0$，记 $\Pi_D=\mathbf1_{\{b\le D\}}$。对固定实 $h\in C_c^\infty$，
$$
        \|[L_{P,q}(g),H_h]\Pi_D\|=O_{D,h,g,q_0}(P^{-1}).
                                                                    \tag{8}
$$
为此在该带用[质量二次式 (1)](../../20261211-ising-c4-02-entropy/metric.md#输入与结论)。$a$ 经 $e^{itH_h}$ 共轭是二次型多项式，二次系数为 $bG_{(h')^2}/2$，由对所有实 $t$ 的非负性得到一次系数的模至多
$C_{D,h}\|v\|\|\sqrt a v\|$。双端放 $(1+a/P^3)^{-1}$，乘 $P^{-3}$，由型预解恒等式得
$$
        \|[(1+a/P^3)^{-1},H_h]\Pi_D\|\le C_{D,h} P^{-3/2}.
$$
这只用 $H_h$ 保持带内 $\sqrt a$ 的型域，由 (7) 成立。将 $\varphi(a/P^3)$ 写成该预解算子的光滑紧支函数，用 Fourier 积分保留对易上盖。所有剖面荷在此带上有界且彼此对易，剩下只付 $C\sqrt P$，证 (8)。

## 在位置谱上按零测集分割

固定 $g,q_0\ne0$，先在 $b\le D$ 带内证明 $\|L_{P,q}(g)w\|\to0$，$w\in\mathcal D$。任取趋于无穷的 $P$ 序列。在带内 $\mathcal D$ 的可数图稠密集上取共同子列，使
$$
          \langle L_{P,q}(g)w,L_{P,q}(g)w'\rangle
$$
均收敛。由一致图界得带内全部 $\mathcal D$ 上的极限，由 (5) 它延为带内 Hilbert 空间上的有界正算子 $T$ 的型。记 $\|w\|_T=\langle w,Tw\rangle^{1/2}$。因 $H_h$ 保持带内 $\mathcal D$，由 (8) 得 $T$ 与全部这类 $H_h$ 对易，也与 $b$ 的谱对易。因此与 $b>0$ 上的完整位置概率 $\nu$ 的全部谱投影对易。$b=0$ 处 $T=0$。

对任一固定光滑紧支 $g_1$，用 (6) 于 $g_1$，(5) 于 $g-g_1$，由三角不等式得
$$
 \|w\|_T
 \le C_\varphi\left(
      \sqrt{|q_0-r|}\,\|g_1\|_2\|w\|
         +r^{-1}\|\sqrt{bG_{|g_1|^2}}\,w\|
         +|q_0|^{-1}\|\sqrt{bG_{|g-g_1|^2}}\,w\|\right).             \tag{9}
$$
右边在带内按 Hilbert 范数连续，故 (9) 作用于任意带内向量。不需要位置谱投影保持质量型域，也不要求对 $g_1$ 抽取极限。

由[位置纯奇异性 (1)](../normal/singular.md#结论)，几乎每份 $\nu$ 都与 Lebesgue 测度互奇异，完整位置多出的平移不改变这个事实。给定 $\epsilon>0$，可取可数个固定光滑紧窗 $0\le\theta_j\le1$，支撑长度均小于 $\epsilon$，使得几乎每份 $\nu$ 至少有一个 $j$ 满足
$$
                    \nu((1-\theta_j)^2)<\epsilon .
$$
确实先取承载质量大于 $1-\epsilon$ 的零测紧集，以有限个有理区间覆盖并稍放大，总长度仍小于 $\epsilon$，在两层有理区间间取固定光滑窗。按满足条件的首个 $j$ 作正交谱分割，记投影为 $P_j$。对 $P_j w$ 用 (9)，取 $g_1=g\theta_j$，得到
$$
    \|P_j w\|_T
      \le C_\varphi\|g\|_\infty
        \left(\sqrt{|q_0-r|\epsilon}
                     +\sqrt D/r+\sqrt{D\epsilon}/|q_0|\right)
                               \|P_j w\|.
$$
因 $T$ 与分割对易，可以直接求平方和。先令 $\epsilon\downarrow0$，再送 $r\to\infty$，得 $T=0$。每一列都可作此提取，所以带内结论成立。用 (5) 于 $(1-\Pi_D)w$ 再去 $D$，证明
$$
        L_{P,q}(g)w\longrightarrow0
            \quad(w\in\mathcal D,\ q\to q_0\ne0).                  \tag{10}
$$

## 零频及任意频带

若 $p/P\to0$，写
$$
       f=\frac{e^{ipy}g}{1+p^2},\qquad
       h_p=\frac{-p^2g+2ipg'+g''}{1+p^2},\qquad f''=e^{ipy}h_p .
$$
可沿子列使 $h_p$ 在共同紧支上光滑收敛到 $h_*$。在横频壳 (2) 直接用 $f$，如 (3) 只做换位，得到
$$
     e^{-ipZ}P^{5/2}\varphi(a/P^3)H_f x
                         = R_x v_{P,p/P}(h_p)+o(1).
$$
由 (3)、(10) 对每个固定 $r>0$ 有 $R_x v_{P,r}(h_p)\to0$，其中 $h_p-h_*$ 用 (5) 的证明控制。对差用 (4)，上极限至多 $C_\varphi\sqrt r\,\|x\|\|h_*\|_2$。令 $r\downarrow0$，即得这一段。若 $p/P$ 趋于非零有限值，直接用 (10) 即得，因额外系数 $p^2/(1+p^2)$ 至多为一。若 $|p|/P\to\infty$，由 (7) 得上盖 $C_{x,g}P/(1+|p|)$。所有频率列均已覆盖，再在所选能量带除去 $\varphi$ 得 (1)。对于同时含两楔输入的有限和，最后一步逐项相加。

在 $b\in I$ 上，$K_*\asymp_I\sqrt a$。由 (1) 在 $a\gtrsim_I d^2 p^3$ 上按二幂求平方和，得到 (2)。以上只证明了固定 $g$ 的调制族，尚未给所有归一化二阶导数的同一小量。
