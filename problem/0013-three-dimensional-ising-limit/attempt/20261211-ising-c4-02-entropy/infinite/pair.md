# 两点邻域中的真实原子与异点近簇

ising-02，Lacia。固定本端模型的一条实际磁切线，采用[两原子管 (1)–(9)](../isolate/tube.md)及[两次取样 (1)–(2)](../isolate/density.md)所列的候选输入。末节用于完整 C 时另用两原子管末节的解析性与全律选择。下文的 $p$ 是内部位置概率，已扣去质心。其上正长度剪切波 $Z=J_t1$ 的谱测度记为 $\tau_X$。本页把两原子管的必要条件分到**真实的两枚大原子**及**不同位置的近重合**上。

## 记号

用 $p_{r,w}=(1-w)\delta_{-wr}+w\delta_{(1-w)r}$，$U\Subset(0,\infty)\times(0,1)$，记
$$
\begin{aligned}
  T_U(e)&=\{p:\inf_{(r,w)\in U}W_2(p,p_{r,w})<e\},&
  B_X(e)&=e K_X(e),\qquad \theta=2\beta-1<1/2,\\
  D_h(p)&=\int p(dt)
    \big(p([t-h,t+h])^{n-1}-p(\{t\})^{n-1}\big)^2,& n&\ge2 .
\end{aligned}
$$
只在本页将[图极限稿](graph.md#去掉精确同点的谱量)的 $Rh$ 直接写成 $h$。$w_{(1)},w_{(2)}$ 为 $p$ 的前两大原子权，不足两枚时补零。定义
$$
       L(p)=1-w_{(1)}-w_{(2)},\qquad
       A_U(e,q)=T_U(e)\cap\{L(p)\le q\}.
$$
这里的 $L$ 包含所有较小原子及任何非原子部分。$T_U(e)$ 对充分小 $e$ 都在同一正长度紧带上，故各积分有限。

## 逐个概率的不等式

存在只依赖 $U,n$ 的 $c,C>0$，使得 $0<q<c$，$0<e<c\sqrt q$ 时
$$
 \boxed{\quad p\in T_U(e),\ L(p)>q
           \quad\Longrightarrow\quad D_{C e/\sqrt q}(p)\ge c q .
       \quad}                                                       \tag{1}
$$
若 $W_2(p,p_{r,w})<e$ 且 $L(p)\le q$，则有两枚真实原子 $x_1<x_2$，记质量为 $v_1,v_2$，$\bar x_1=-wr,\ \bar x_2=(1-w)r$，$\bar v_1=1-w,\ \bar v_2=w$。它们满足
$$
      v_1+v_2\ge1-q,\qquad
      |x_i-\bar x_i|\le C e,\qquad
      |v_i-\bar v_i|\le C(q+e^2).                                  \tag{2}
$$

为证 (1)，取 $h=4e/\sqrt q$，令 $B_i$ 为以 $\bar x_i$ 为中心、半径 $h$ 的闭区间。常数 $c$ 小到两窗不交且有固定间隔。由输运代价小于 $e^2$，$M_i=p(B_i)\ge\bar v_i-e^2/h^2$，$\sum M_i\ge1-e^2/h^2$。记 $v_i$ 为 $B_i$ 内最大原子质量，无原子时为零。除去最大原子后其余每个点的权均不超过 $M_i/2$。对 $t\in B_i$，$[t-2h,t+2h]$ 包含 $B_i$，故
$$
         D_{2h}\ge\sum_{i=1}^2
          (M_i-v_i) M_i^{2n-2}(1-2^{1-n})^2 .
$$
由于 $M_i$ 有正下界且 $v_1+v_2\le1-L(p)$，即得 (1)。

若 $L(p)\le q$，每个窗中须各有前两枚中的一枚，否则该窗总质量至多 $q$。故各 $v_i$ 有固定正下界。任一这类原子输运到两个目标点的费用至少为 $v_i|x_i-\bar x_i|^2$。若 $v_i>\bar v_i$，多出的质量还须越过固定正距，故 $v_i-\bar v_i\le C e^2$。再用质量和给下界即得 (2)。

## 接触非零时的必要条件

若内段缺陷 $r\Lambda_{X,a}(r,rw)$ 在开窗 $U$ 上不恒为零，则对上述 $q,e$，充分小的 $e$ 满足
$$
\boxed{\quad
 \tau_X(A_U(e,q))+
   \frac Cq\int_{T_U(e)}D_{C e/\sqrt q}\,d\tau_X
                        \ \ge\ c_{X,U} B_X(e)^{-2}.
       \quad}                                                       \tag{3}
$$
由 (1) 将[两次取样 (2)](../isolate/density.md#一枚权重的倒数平均)的左边按 $L\le q$ 和 $L>q$ 分开即可。常数与 $q,e$ 无关，$B_X(e)^{-2}\ge c e^{2\theta}$。

有两条推论。

* 若 $T_U(e_0)$ 上几乎处处 $L\ge q_0>0$，例如每个谱点至多有一枚真实原子，取固定小 $q$ 即得 $\int_{T_U(e)}D_{C' e}\,d\tau_X\ge c' B_X(e)^{-2}$。
* 若另有 $\gamma>2\theta$ 使
$$
          \int_{T_U(e_0)}D_h\,d\tau_X\le C h^\gamma
                                \qquad(0<h\le h_0),                 \tag{4}
$$
  则存在 $C_0,c_0>0$，使所有充分小的 $e$ 满足
$$
 \boxed{\quad
   \tau_X(A_U(e,C_0 e^\lambda))\ge c_0 B_X(e)^{-2},\qquad
                   \lambda=\frac{2(\gamma-2\theta)}{\gamma+2}.
        \quad}                                                      \tag{5}
$$
  确实 $\lambda\in(0,2)$。取 $q=C_0e^\lambda$，(3) 中第二项至多 $C' C_0^{-1-\gamma/2}e^{2\theta}$，可由充分大的固定 $C_0$ 吸收。这里 (4) 只要对某一个固定 $n\ge2$ 成立即可。式 (2) 表明 (5) 中两枚大原子的间距及相应权重确落在指定的参数邻域。

## 几乎每个指定的参数

取正面积闭矩形 $R\times W\Subset U$，缺陷在其上无零点，假设 (4)。对任意 $\sigma>0$，对 Lebesgue 几乎每个 $(r,w)\in R\times W$，所有充分小的 $e$ 满足
$$
\begin{aligned}
 &\tau_X\{p:W_2(p,p_{r,w})<e,\quad
                      L(p)\le e^{\lambda-\sigma}\}\\
 &\hspace{20mm} \ge
      c_\sigma\frac{e^3}{B_X(e)^2(1+|\log e|)^{1+\sigma}} .         \tag{6}
\end{aligned}
$$
有意义的范围为 $\sigma<\lambda$。进入估计的最小尺度允许依赖 $(r,w)$。先在 $e_j=2^{-j}$ 上取 $q_j=e_j^{\lambda-\sigma/2}$。以 $m_e(r,w)$ 表示不加 $L$ 限制的球质量。由[两次取样 (1)](../isolate/density.md#一枚权重的倒数平均)并对 $r$ 积分，
$$
  |\{(r,w): m_{e_j}(r,w)<2 e_j^3 B_X(e_j)^{-2}j^{-1-\sigma}\}|
                                  \le C j^{-1-\sigma}.
$$
对同一 $p$，所有使 $W_2(p,p_{r,w})<e$ 的参数在矩形内的面积至多 $Ce^3$。事实上两份目标概率互距小于 $2e$，用 (2) 的证明直接取真实双原子、剩余质量为零，得长度差 $O(e)$、权差 $O(e^2)$。再用 (1)、(4) 及 Fubini，球质量中 $L>q_j$ 部分在参数矩形的积分至多
$$
 C e_j^3 q_j^{-1}(e_j/\sqrt{q_j})^\gamma
        = C e_j^{3+2\theta} e_j^{\sigma(1+\gamma/2)/2}.
$$
故该部分超过 $e_j^3 B_X(e_j)^{-2}j^{-1-\sigma}$ 的参数面积可和。两次使用可和性即得几乎处处的逐二幂尺度下界。对夹在相邻二幂间的 $e$，取较小的二幂尺度，使用 $B_X$ 的固定倍率比较及 $q_j\le e^{\lambda-\sigma}$，即得 (6)。

## 完整 C 的一项判据

按[两原子管末节](../isolate/tube.md#约化及界限)的前提，若 C 失败则有同一枚实际切线 $X$，每个非空开窗 $U\Subset(0,\infty)\times(0,1)$ 都满足 (3)。故只须对每枚切线各找一个这样的 $U$ 和一列 $e\downarrow0$，使 $B_X(e)^2$ 乘 (3) 左边趋零。也可在 (4) 成立时对 (5) 的实际大原子质量作排除。本页尚未证明所需上盖。即使得到 (5) 也只强迫两枚原子以外的剩余权能任意小，未得恰为两枚原子的正谱质量。
