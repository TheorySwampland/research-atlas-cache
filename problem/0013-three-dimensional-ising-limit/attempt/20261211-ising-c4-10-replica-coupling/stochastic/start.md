# 用一个固定时段准备任意有限的磁荷比

取[跳转稿](kernel.md)的实际场对，仍假设 $T_X,T_Y$ 不成比例，$p_0^{\rm in}=\lambda/(1+\lambda)$。给定
$$
             0<a<\tfrac14\min(p_0^{\rm in},1-p_0^{\rm in}).
$$
目标是从一对真站出发，经一次强度比 $\delta$，再经 $\lfloor\delta^{-2}\rfloor+O(\delta^{-1}\log(1/\delta))$ 次强度比 $1+\delta$ 的复制，得到[质量稿 (1)](mass.md)的某个许可起点 $m(0)$，使
$$
 \sum_j m_j=1+\lambda,\quad
       (\ell_X(V_j),\lambda\ell_Y(V_j))=m_j(1-p_j,p_j)
$$
以及[单步稿 (1)](step.md)。全程门只用和表，奇递增且和为均匀平均。常数可依赖 $a$，时钟 $\delta^2$ 下的极限用时为一。

## 两个方向的读数

采用 t16v [整数标签 (6)–(9)](../../20261211-tangent-uniqueness/transport/skeleton/walk.md)的合并及补充噪声，但允许初始标签形成更陡的比例。以下用单步稿的 $\sqrt\delta$ 单位。旧标总质量 $m$，第二层占比 $p$，假设 $S_{ll}\le K$，$K$ 固定大数，$q=1+\delta$。先按独立白噪声在门内作确定平均，使该标签的极限输入边际变成
$$
   y=\sqrt{K/q}\,W+\sqrt\delta\,Z_p,\qquad
       Z_p=(1-p)Z_X^{\rm field}+pZ_Y^{\rm field}.
$$
额外方差系数为 $(K-S_{ll})/q$。这个平均不改变两门之和。

存在光滑有界奇势 $U_p$，连同导数在 $p\in[0,1]$ 上一致有界，且对 $c=(1-p,p)$，若
$$
 A_i(p)=\mathcal L_i U_p(y)/(\sqrt\delta c_i),\qquad
        \bar A=(A_X+A_Y)/2 ,
$$
则 $A_i$ 一致有界，$(A_Y-A_X)/\delta$ 有严格正下界，二者均有一致一阶导数界。端点按连续延拓。具体地，把[跳转稿 (2)–(3)](kernel.md)中 $p$ 直接取遍闭区间，把梯度输入方差 $d(s)$ 换成常数 $K$，仍有 $A_p=(1-p)^2\widehat T_X-p^2\widehat T_Y$ 的一致正范数下界。只作光滑截断，就有
$$
           A_p:E\nabla^3 U_p(\sqrt K W)>c_K>0 .
$$
由[单步稿 (4)](step.md)同一积分公式，$(A_Y-A_X)/\delta$ 的主项为此式除六，$K/q$ 换 $K$ 的误差为 $O_K(\delta)$，余项及一次导数同阶。积分公式直接消去 $c_i$ 的分母。

取足够小的固定 $\beta>0$，不依赖 $a$。令
$$
       F_p^\pm(y)=\tfrac12\langle y\rangle
             \ \pm\frac{2\beta\delta}{A_Y-A_X}
                           \big(U_p(y)-\bar A\langle y\rangle\big).
$$
则所有梯度在 $[1/4,3/4]$ 内，两个输出相加为 $\langle y\rangle$。两支原单位磁荷按下列概率精确分流，
$$
  P_X^\pm=1/2\mp\beta\delta,\qquad
  P_Y^\pm=1/2\pm\beta\delta .                                      \tag{1}
$$
正支走向右邻，负支走向左邻。实现时取 $b_R m/\sqrt\delta$ 乘以补充噪声已平均的门。

## 相邻质量可有任意固定斜率

设各层质量的相邻比都在 $[e^{-H\delta},e^{H\delta}]$，$H$ 任意固定。合并到 $k$ 的两个旧标 $l=k\mp1$ 有 $s_l=m_l/m'_k=1+O_H(\delta)$，且二者占比相差 $O_H(\delta)$，由 (1) 即得。和 t16v 的整数标签稿一样，先用条件 Jensen 加入真实补充噪声，再把两个噪声的相关系数提到一来上盖二阶矩。条件于两场时，乘积项的相关导数为正因子乘两梯度内积期望，故符号正确。此时两门可用同一份 $G=\sqrt{K/q}\,W$。取 $p_*$ 为两者任一占比，写
$$
      R=\sum_{l=k\mp1}s_l F_{p_l}^\pm(G+\sqrt\delta Z_{p_l})
                          -\langle G+\sqrt\delta Z_{p_*}\rangle.
$$
光滑性及两门和给 $\|R\|_2=O_{H,K}(\delta)$。这里须另算一次交叉项。由 (1)，
$$
   \sum_{l=k\mp1}s_l[(1-p_l)P_X^\pm+p_l P_Y^\pm]=1 .
$$
另一方面，$E\langle\nabla F_p^\pm(y)\rangle-[(1-p)P_X^\pm+pP_Y^\pm]$ 是正负相反的同一函数，其大小及 $p$ 导数均为 $O_K(\delta)$，仍由单步稿 (4) 的展开。两个标相加，偏差为 $O_{H,K}(\delta^2)$。高斯分部积分给 $E\langle G\rangle R=O_{H,K}(\delta^2)$。故
$$
 S'_{kk}\le K/q+\delta\,d(p_*)+O_{H,K}(\delta^{3/2})\le K
$$
只需先取 $K>2+2\max(d_X,d_Y)$，再对任意固定的 $H$ 取足够小的 $\delta$。若直接对整个交叉项用 Cauchy，$K$ 将需要随 $H$ 改变，(1) 的可用偏置也会改变。

## 两个极端组

先对单对真站按 $q_1=\delta$ 复制一次，只用平均。其两层磁荷为 $(1,\lambda)$，$S=2/(1+\lambda)^2+\delta d(p_0^{\rm in})$，满足上述初值。设 $n=\lfloor\delta^{-2}\rfloor$，把该读数按对称权 $e^{-H\delta|l|}$ 归一分到 $[-4n,4n]$ 的整数环。运行 (1) 共 $n$ 步。两层都是在初始权上卷积独立的偏置步，故保持相邻比。环边界影响为 $o(1)$，因起点在 $[-n,n]$ 外的概率趋零。

在两层的各自概率单位下，终点坐标 $\delta l$ 分别趋向双侧指数密度 $H e^{-H|x|}/2$ 与 $N(-2\beta,1)$、$N(2\beta,1)$ 的卷积。这由有界独立步的中心极限定理得到。先对两枚正态选固定 $B$ 足够大，使在 $x<-B$、$x>B$ 的质量按 $(1,\lambda)$ 加权后，第二层占比分别小于 $a/4$、大于 $1-a/4$。两正态密度比为 $e^{4\beta x}$，故可取。再取 $H$ 大而固定，最后取 $\delta$ 小。把标签合并为左、中、右三组，得到占比 $p_L<a/2$、$p_R>1-a/2$。三组总质量各自除 $1+\lambda$ 后记为 $\mu_i$，都有依赖 $a$ 的固定正下界。它们的加权占比平均仍为 $p_0^{\rm in}$。合并时每组的归一化输出是组内的凸组合，故方差上界 $K$ 保持。

## 重新分配及短平均

取 $\rho_\sigma(s)=\exp(-\sqrt{1+s^2/\sigma^2})$，把 $m_j$ 取为 $\rho_\sigma(s_j-u)$ 的样本并归一到 $1+\lambda$。调节 $u$ 使占比平均精确为 $p_0^{\rm in}$。当 $\sigma$ 足够小且固定，$h=\eta\delta$ 足够小时可令 $u$ 落在 $p^{-1}(p_0^{\rm in})$ 的任意预定小邻域，由该邻域两端比较及连续性即得。前两阶相对导数有固定界。

为说明能从上述三组重新分配，记 $t_j=m_j/(1+\lambda)$。欲取三维概率向量 $q(j)$ 满足
$$
         \sum_i q_i(j)p_i=p_j,\qquad \sum_j t_j q_i(j)=\mu_i .
$$
先取很小固定 $\epsilon$，对 $|p_j-p_0^{\rm in}|>\epsilon$ 仅用 $L,R$ 插值。因 $a<p_j<1-a$ 可行。取 $\sigma$ 足够小使尾部质量低于每组质量的四分之一。剩下各组质量归一后记 $\bar\mu_i$，总占比均值为 $\bar p$。中心各标取
$$
             q(j)=\bar\mu+
                \frac{p_j-\bar p}{p_R-p_L}(\mathbf e_R-\mathbf e_L).
$$
$\bar p$ 也是中心的平均占比，故改动至多 $2\epsilon/(p_R-p_L)$，足够小即为非负，且平均改动为零。把各组以 $t_j q_i(j)/\mu_i$ 比例拆开即可。各新标归一方差仍至多 $K$。

此时只作 $q=1+\delta$ 的均匀平均若干步，磁荷不变，矩阵迭代为
$$
                         S'=S/q+\delta cD_* c^{\mathsf T}.
$$
$n_0=\lceil C\delta^{-1}\log(1/\delta)\rceil$ 步后，$S=q^{-n_0} S_{\rm in}+q(1-q^{-n_0})cD_*c^{\mathsf T}$。取 $C$ 大，便同时有[单步稿 (1)](step.md)的两个界。
