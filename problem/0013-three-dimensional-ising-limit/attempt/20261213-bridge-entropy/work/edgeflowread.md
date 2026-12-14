# 熵形状单独决定二点，长棒系数给出单调的磁荷方差率

## 1　变细而保持长度

沿用[原格长棒 (1)–(8)](edgeflowrod.md)、[连续接触三块](edgeflowlimit.md)、[熵形状](edgeflowshape.md)及其候选前提。取任何实际磁切线 $X$，磁二点记作 $G_X(t)$，按 $G_X(1)=1$ 归一。采用实际磁切线的旋转不变性和[轴向 Laplace 表示](criticalchannel.md)第 3 节。记
$$
   J_X(r,k)=J_X(r,(k-1)r,r;r,r)
      =\Phi_X((k+1)r,r,r)-2\Phi_X(kr,r,r)+\Phi_X((k-1)r,r,r),
$$
左侧是右侧五参量条件互信息的简记，$k\ge2$ 整数。置 $k_t=\lfloor t/r\rfloor$。

**纸面候选定理。** 有 $\eta>0$，对每个正的紧区间，所有实际切线一致，
$$
  \boxed{\qquad
     G_X(t)=\sqrt{J_X(r,k_t)/J_X(r,k_1)}+O(r^\eta),\qquad r\downarrow0.
             \qquad}                                               \tag{1}
$$
因此二点不同的两枚切线一定有不同的真自旋熵形状。只读长棒上的轴向二阶差分就够了，允许熵中附加任意随横截面变化的轴向仿射项。式 (1) 不要求 $X$ 自身回归，也不先假设磁临界指数存在。

证明。沿给出 $X$ 的整数尺度 $R$，先固定 $k$ 取极限。由原格长棒与接触三块，
$$
       \limsup_R\left|2J_X(1,k)/G_X(k)^2-\ell_R^2\right|
                       \le C k^{-\eta}.
$$
送 $k\to\infty$，得到 $\ell_R\to\ell(X)$，$c\le\ell(X)\le C$，只依赖 $X$。反过来 $\ell(X)^2$ 是上述连续读数比的统一极限，故连续。用放大距离 $r$ 并重新归一的切线 $\sigma_{\log r}X$，得到
$$
       \sqrt{2J_X(r,k)}
          =\ell(\sigma_{\log r}X)
                  \frac{G_X(kr)}{G_X(r)}(1+O(k^{-\eta})).           \tag{2}
$$
同一宽度、两种长度相除即消去整份系数。由 Laplace 表示及滑动幂，$|tG_X'(t)|\le C G_X(t)$，故相对取整误差 $O(r/t)$。缩小 $\eta$ 即得 (1)。

## 2　单调量及其尺度权重

定义
$$
             A_X(r)=\frac{\ell(\sigma_{\log r}X)}{rG_X(r)} .
$$
则 $A_X$ 连续且随 $r$ 不减。为证之，先取整数横宽 $R$。在原格取长 $n$、横宽 $R$ 的棒 $U_{n,R}$，记 $L_{n,R}$ 为观察棒内全部自旋后的远磁荷，使用原格长棒第 4 节**未乘** $g_R$ 的 $L$。由该稿 (8)
$$
                 \lim_{n\to\infty}\frac{E L_{n,R}^2}{n}
                           =\frac{\ell_R}{R g_R^2}.
$$
先沿 $R$ 的整数倍成立，其余长度用两端整倍棒夹住，因为包含给出磁荷的条件期望投影。对固定 $n$ 同一投影关系给横宽的单调性，故右边随 $R$ 不减。沿实现 $X$ 的原格列 $N$，取 $R=\lfloor rN\rfloor$，两边乘以 $Ng_N^2$，得所称连续单调性。

这也给一条仅含熵的比较。对 $r,s>0$ 固定，$u\to\infty$ 时有
$$
 \frac{s\sqrt{J_X(r,\lfloor u/r\rfloor)}}
      {r\sqrt{J_X(s,\lfloor u/s\rfloor)}}\ \longrightarrow\
                       A_X(r)/A_X(s).
$$
由于
$$
         A_{\sigma_{\log t}X}(r)=t G_X(t) A_X(tr),
$$
单调量带非平凡的尺度权重。事实上 $A_X(tr)/A_X(r)\ge c t^{2\alpha-1}$ 对 $t\ge1$ 成立。即使切线是固定点，这个量仍可无界增长。此处单调性无法排除对数周期，随手去掉 $1/(rG_X(r))$ 也没有证明剩余 $\ell(\sigma_{\log r}X)$ 单调。

## 3　单根格线的熵尾

原格长棒定理还有一个不需连续接触定理的检验。设 $F_1(n)$ 为同一直线上 $n$ 枚连续原格自旋相对于独立公平符号的相对熵。精确有
$$
   F_1(n+1)-2F_1(n)+F_1(n-1)=I_1(n).
$$
由 $I_1(n)=O(n^{-4\alpha})$，存在常数 $a,b$ 使
$$
 \begin{split}
   F_1(n)-an-b
       &=\sum_{j>n}(j-n)I_1(j)\\
       &=\frac{\ell_1^2}{2G(e_1)^2}
          \left(\sum_{j>n}(j-n)G(je_1)^2\right)(1+O(n^{-\eta}))
       \asymp n^2G(ne_1)^2 .
 \end{split}                                                       \tag{3}
$$
右首项是绝对收敛且趋零的和，二阶差与左侧相同，故只差仿射函数。可比性上侧按二幂档给出，用 $4\alpha>2$，下侧取 $2n\le j\le3n$ 即可。$a,b$ 分别吸收长度与端点项。

沿实现 $X$ 的原格列 $N$，(3) 右边除以 $N^2G(Ne_1)^2$，在 $n=\lfloor Nt\rfloor$ 处趋于
$$
       \frac{\ell_1^2}{2G(e_1)^2}\int_t^\infty(u-t)G_X(u)^2\,du .
$$
由滑动幂控制尾，有限段按磁二点收敛。更直接地，任意固定 $t>0$ 时
$$
             I_1(\lfloor Nt\rfloor)/I_1(N)\ \longrightarrow\ G_X(t)^2.
$$
故原格单线条件互信息有正则变差，等价于所有实际磁切线有同一磁二点。后一条件给所有尺度比极限，连续乘法函数必是幂。这里的等价只涉及二点，全磁律仍可能含有二点不可见的数据。
