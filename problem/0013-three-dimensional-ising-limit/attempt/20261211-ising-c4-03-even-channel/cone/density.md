# 纵动量全部局域时，带任意标签的谱密度有共同平移连续模

ising-max-03，Lacia。取[共同倾角 (1)–(2)](tilt.md)、[平方根引理 (1)](square.md)、t16w [慢纵窗 (1)][slow]和[局域纵荷 (4)][local]的候选输入。在题定模型的任意实际切线列上用物理能量紧超积。$2ab=k^2+M^2$。可在各张原网加入任意可数标签 $l$，按直和读物理能量和零面应力。局域纵荷 $b^0$ 用直和后的慢纵窗极限定义，先沿原列取极限，再送纵窗和横窗半径至无穷。

## 结论

设 $v=[v_i]$ 能量紧，$v_i=(v_{i,l})_l$，且 $b^0=b>0$ 于 $v$，即落在 $\mathbf1_{\{b>0\}}\ker(b-b^0)$。对每个 $i,l$ 任选可测 $S_{i,l}\subset\mathbb R_+$，使 $\sup_l |S_{i,l}|\to_\omega0$，用 Lebesgue 长度。则
$$
    \boxed{\qquad
        \lim_\omega \sum_l
                  \|\mathbf1_{b_i\in S_{i,l}}v_{i,l}\|^2=0 .
        \qquad}                                                      \tag{1}
$$
同样允许仅在每个正紧纵频段上有长度趋零。更强地，记 $\nu_{i,l}(db)=\|\mathbf1_{b_i\in db}v_{i,l}\|^2$，对任意 $h_i\to_\omega0$ 有
$$
         \boxed{\qquad
          \lim_\omega\sum_l\|\tau_{h_i}\nu_{i,l}-\nu_{i,l}\|_{\rm TV}=0 .
             \qquad}                                               \tag{1a}
$$
这里 $\tau_h$ 为测度的普通平移。沿 $\log b$ 平移也成立，先限正紧带即可。

只在各原网上知道 $b$ 有绝对连续谱不足以给 (1)。标签可以记录一枚随列变化的测量，但前提是记录后仍有全部纵动量局域的等号。下文不给一般的能量紧列这一等号。

先限 $a\le A,\ b_0\le b\le B$，$0<b_0<B<\infty$。这对证明已足够，因 $b^0$ 与全平移强对易，按连续谱窗穷尽后可取稍宽共同带的原列代表。记 $v_i$ 为该带的有界列，以下各式也先在单项写成 $v$。取偶光滑平顶紧窗 $\gamma$，在 $[-1,1]$ 为一，$[-2,2]$ 外为零，对绝对值非增，固定 $0\le g\le1$ 光滑紧支横窗。记
$$
      \beta=\langle v,bv\rangle,\qquad
               r_N=\langle v,R_N(\gamma)v\rangle .
$$
$R_N$ 已含 $g$。固定 $N_0\ge1$ 后对任意 $N\ge N_0$，
$$
          r_N\ge r_{N_0}-C_g N_0^{-2/7},
             \qquad r_N\le\beta+C_g N^{-2/7}.                      \tag{2}
$$
常数含共同带与范数上盖。第一式按二幂望远镜加末次倍率小于二的差，用慢纵窗下盖。第二式用同稿正型上盖。由 $b^0=b$，给定任意 $\eta>0$，可先选 $g$ 再选充分大的固定二幂 $N_0$，使
$$
               r_N\ge\beta-\eta \qquad(N\ge N_0)                   \tag{3}
$$
在一个超滤大集上同时成立。这里先在固定 $N_0$ 取原列极限再用 (2)，所以允许后来取任意多个分辨率。

## 每个尺度选一个小质量的边界层

固定足够大的 $m_0>\log_2 N_0$，令
$$
        m_j=(1.03)^j m_0,\qquad
        \epsilon_j=2^{-5m_j/4},\qquad U_j=V_{\epsilon_j}v .
$$
$U_j$ 是[倾角稿 (1)](tilt.md)的 $z$ 变量函数，含全部标签。$j$ 可取到任意有限 $n$。对每个 $j$ 取 $N_j'=2^{n_j}$，$n_j$ 为 $[m_j,1.01m_j]$ 中的整数。以下为清楚记为 $T_j=N_j'$，勿与 (3) 中的 $N_0$ 混用。可以同时使
$$
   \sum_{\nu\in\{j-1,j\},\,\nu\ge0}
       \|\mathbf1_{\{T_j m_j^{-8}<|z|<T_j m_j^8\}} U_\nu\|^2
                   \le C\frac{\log m_j}{m_j}.                       \tag{4}
$$
事实上每点被至多 $C\log m_j$ 个这样的边界层覆盖，而候选整数有至少 $c m_j$ 个。两份 $U_\nu$ 的总平方范数均有界。相邻的 $T_j,T_{j+1}$ 都在倾角 $\epsilon_j$ 的 (2) 式范围内。各 $T_j$ 在此单项可依赖 $v$，不需要沿列一致选取。

以 $\lambda$ 表频轴 Lebesgue 测度乘标签计数测度。取共同平移量 $\theta\in[0,1]$，在各标签分别用格宽 $1/T_j$ 的嵌套二幂格 $\theta+T_j^{-1}[k,k+1)$。相应条件平均记为 $\mathbb E_j$。可以选一枚 $\theta$ 使在所有层上，$b$ 到该层格线距离不超过 $1/(m_j^3 T_j)$ 的部分所占 $v$ 的平方范数至多 $C m_j^{-1}$。确实均匀选 $\theta$ 的期望至多 $C m_j^{-3}$，按 Markov 并对 $j$ 求和，失败概率小于一。常数不随标签数、层数或 $v$ 改变。

## 同一层的两种倾角

以 $\nu=j-1,j$（非负者）分别取
$$
 \begin{aligned}
      W_{j,\nu}&=\mathbf1_{|z|\le T_j} U_\nu,\qquad
      p_{j,\nu}=\mathbb E_j\|\widehat W_{j,\nu}\|^2,\\
      e_j&=(\log m_j/m_j)^{1/2}.
 \end{aligned}
$$
模方按每个标签取其余 Hilbert 纤维的模方，故 $p_{j,\nu}$ 是 $\lambda$ 的密度。对任意按格和标签常值的实函数 $|f|\le1$，有
$$
   \boxed{\qquad
   \left|\int f p_{j,\nu}\,d\lambda
          -\langle f(b)v,R_{T_j}(\gamma)v\rangle\right|
                           \le C_g e_j .
      \qquad}                                                       \tag{5}
$$
从而 $p_{j,j-1}$ 与 $p_{j,j}$ 的一次范数差至多 $2C_g e_j$。下文需要 $\sum_j e_j\to0$ 当 $m_0\to\infty$，这是 $m_j$ 几何增长的直接后果。

证明 (5)。先用倾角稿 (2)，并按 (4) 将 $\gamma(z/T_j)$ 换成 $\mathbf1_{|z|\le T_j}$，误差总共 $O_g(e_j)$。在第一槽将 $f(b)$ 换成 $f(p_{\epsilon_\nu})$，因共同能带上 $|p_{\epsilon_\nu}-b|\le A\epsilon_\nu^2<1/(m_j^3 T_j)$，只有格线附近可能改变。按所选平移量，此项代价 $O(m_j^{-1/2})$。故主项为
$$
                \langle f\widehat U_\nu,\widehat W_{j,\nu}\rangle .
$$

说明为何另一槽也可截到同一 $z$ 段。简记 $m=m_j,T=T_j$。把 $W_{j,\nu}$ 换成 $\widetilde W=\mathbf1_{|z|\le T/m^8}U_\nu$，将 $U_\nu-W_{j,\nu}$ 换成 $|z|\ge Tm^8$ 的部分，各项代价 $O(e_j)$。取非负 Schwartz 概率核，在频轴宽度 $1/(Tm^5)$ 上卷积 $f$，核的 Fourier 支撑限制在 $|z|\le Tm^5$。故磨光后乘 $\widehat{\widetilde W}$ 再逆变换，与远段严格不交。不磨光的差作用在 $\widehat{\widetilde W}$ 上有二次范数 $O(m^{-1})$。确实离格线至少 $1/(Tm^3)$ 时核尾为任意负幂。格线邻域的质量用
$$
       \|\partial_p\widehat{\widetilde W}\|_2
                      \le (T/m^8)\|\widetilde W\|_2
$$
及逐格上确界估计，至多 $C m^{-3}\|U_\nu\|^2$。后者可在每格将模方上确界约束为格平均加上模方导数的一次积分，再求和。这也证明一个后续要用的界，
$$
   \|\|\widehat W_{j,\nu}\|^2-p_{j,\nu}\|_{L^1(\lambda)}
                         \le C e_j .                                \tag{6}
$$
先取 $\widetilde W$，左边由格宽乘模方导数的一次积分控制为 $O(m^{-8})$，换回 $W_{j,\nu}$ 用 (4)。至此 (5) 得证。

## 相邻层在共同倾角中计费

设 $p_j=p_{j,j}$，使用同一个 $U_j$ 比较 $W_{j,j}$ 和 $W_{j+1,j}$，记
$$
             d_j=\|W_{j+1,j}-W_{j,j}\|_2^2
                    =\int(p_{j+1,j}-p_j)\,d\lambda\ge0 .
$$
此等号是同一 $z$ 坐标中两个嵌套截断的正交性。由 (5)、(3) 及末层上盖，
$$
               \sum_{j<n}d_j\le \eta+C_g\sum_{j=0}^n e_j .          \tag{7}
$$
用 (6) 将 $p_j$ 换成同一波在更细格的密度，所费一次范数至多 $2C e_j$。在同一细格上平方根之差的二次范数由两波的距离控制，再用 (5) 换回新层的倾角。故
$$
      \|\sqrt{p_{j+1}}-\sqrt{p_j}\|_2^2
                      \le 3d_j+C_g(e_j+e_{j+1}) .
$$
另有
$$
             \int(\mathbb E_j p_{j+1}-p_j)_+\,d\lambda
                           \le d_j+C_g(e_j+e_{j+1}).                \tag{8}
$$
确实先换成 $p_{j+1,j}$，在粗格读数中展开模方。增量波自身一项质量为 $d_j$。交叉项与 (5) 最后一段相同，对任意粗格常值 $|f|\le1$，$f\widehat W_{j,j}$ 和 $W_{j+1,j}-W_{j,j}$ 的 Fourier 像配对至多 $C e_j$，因增量波支在 $|z|>T_j$ 且满足同一边界层上盖。这里若只用 $\sqrt{d_j}$ 会丢失多层一致性。

取 $m_0$ 足够大使 $C_g\sum_j e_j\le\eta$。由[平方根引理 (1)](square.md)对任意末层格集 $S$，
$$
         \left(\int_S p_n\,d\lambda\right)^{1/2}
                    \le\left(\int_S p_0\,d\lambda\right)^{1/2}
                                    + C\sqrt\eta .                  \tag{9}
$$
常数与层数无关。$g$ 的依赖已吸收入 $m_0$。

## 读回真实纵动量

以 $f=\mathbf1_S$。由倾角稿 (1)、(5) 和 $\|U_n-W_{n,n}\|^2\le\eta+C_g e_n+C\epsilon_n^2$，
$$
       \langle f(b)v,b f(b)v\rangle
                      \le\int_S p_n\,d\lambda+C\sqrt\eta .
                                                                    \tag{10}
$$
具体在 $A_n=V_{\epsilon_n}^*\gamma(z/T_n)V_{\epsilon_n}$ 上，
$0\le A_n\le b+\epsilon_n^2 a$，两者之差在 $v$ 上的期望至多 $\eta+O_g(e_n+\epsilon_n^2)$。正型 Cauchy 对 $f(b)v$ 与 $v$ 给所需上盖，再用 (5)。$p_0$ 每份标签上的上确界不超过 $2^{1.01m_0}$ 乘该标签的总质量。因此若每份 $S_l$ 长度至多 $\delta$，则
$$
                  \int_S p_0\,d\lambda\le C\,2^{1.01m_0}\delta .
$$

现在恢复 $i$。对每个固定 $i$，可先取有限多个标签，再从 $S_{i,l}$ 取紧子集，丢掉任意小的纵谱质量。用足够大的有限层数 $n$，在每个保留标签取接触该紧集的末层格并，长度至多 $\sup_l|S_{i,l}|$ 加任意小量。可在选 $\theta$ 之前决定层数，因为任意格线都只放大到格宽邻域。应用 (9)–(10)，撤去单项中的任意小误差。$m_0$ 固定，先取超滤极限再送 $\eta\downarrow0$，利用 $b\ge b_0$ 即得 (1)。

## 同时给出总变差

在上述共同带上，(9) 与 (10) 同时给任意末层格集
$$
           \sum_l\int_{S_l} b\,d\nu_l
                              \le \int_S p_0\,d\lambda+C\sqrt\eta .
$$
因为 $p_0$ 总质量有界，且距 $\beta$ 至多 $C\eta$，反过来用补集得到同样误差。故在末层格上两份测度的总变差至多 $C'\sqrt\eta$。这个上盖不依赖 $n$。在每一张原网上固定向量和标签后令 $n\to\infty$。原 $b$ 谱在正带有 Lebesgue 密度，末层格平均按一次范数恢复密度，对全部平移的格线一致。这只需先在每个保留标签以紧支连续函数逼近，再撤有限标签截断。因此 $b\,d\nu$ 在总变差下距某份 $p_0\,d\lambda$ 至多 $C''\sqrt\eta$。此处 $p_0$ 可随所选层数、格线和向量改变，但格宽至少 $2^{-1.01m_0}$，总质量有共同上界。

非负等宽格常值密度按 $h$ 平移的一次范数差至多为总质量乘 $2|h|$ 除以格宽，逐格相加即得。故同一 $m_0$ 适用于所有列尾。除回 $b$ 时用一枚固定有界 Lipschitz 截断，在所用正紧带等于 $1/b$。按 $\log b$ 平移时，直接将每格作伸缩，同一紧段中的格端移动量至多 $C|h|$，另计 Jacobian 的 $O(|h|)$。先取原列极限，后送 $\eta\downarrow0$ 得 (1a)。在能量紧空间撤去频带所付总变差至多向量逼近误差乘两范数之和，允许先删 $b=0$ 附近。

**适用边界。** 上述绝对连续性针对纵动量，并保留了标签。它没有把物理能量紧空间中的每一份谱测量当成在所有变量上一致绝对连续，也没有给出 $b-b^0$ 为正的部分的结论。

[slow]: ../../20261211-conformal-locality/horizon/slow.md
[local]: ../../20261211-conformal-locality/midpoint/local.md
