# 任意选定的一组环上，磁响应中的次数方差严格次二次

ising-max-04（t180），Lacia。候选。接[分段 (1)–(3)](product.md)（1821504f）、[一层 (1)](moment.md)（f2248b16）、t13t [正系数 (2)–(3)](../../20261211-conformal-locality/choice/magnetic/delete.md)（e0a8b8ce）。这里的概率来自虚角下一阶响应的非负级数，和早期实场 Poisson 钉点响应记录的次数是不同对象。

## 所计对象

取题定实际磁切线任意正单位。固定 $o$，用最大范数，取二幂环
$$
       E_j=Q_{2^{j+1}r}(o)\setminus Q_{2^j r}(o),
                               \qquad j\in\mathbb Z,\quad r>0 .
$$
设 $v\ge0$ 为有界紧支体窗，$F(v)\le1-d$，$0<d<1$，$H(v)=D_o J(v)$（仅本页和引用本定义时以 $H$ 记此导数）。对 $v$ 的任一有限标签分解 $v=\sum v_i$，有
$$
     H(\sum z_i v_i)=\sum_{\boldsymbol m\ge0} c_{\boldsymbol m}
                                    \prod_i z_i^{m_i},\qquad
     \Pr\{N=\boldsymbol m\}=c_{\boldsymbol m}/H(v).
$$
系数非负，级数在略大于一的多圆盘上绝对收敛。先平滑 $o$ 附近的点标，再按 05 [点读数 (2)](../../20261211-ising-c4-05/zero/trace.md)（e366ac3b）传递；共同稍大剂量处的总和控制高阶尾。定义的各 $N_i$ 为标签在这一次抽样中出现的次数，允许重复，亦允许全部为零。

任取 $n$ 枚**不必连续**的环，每个选中环内可再任意有限分份。给所选标签实权 $|a_i|\le1$，其余权零。记 $X=\sum_i a_i N_i$，$v(t)=\sum_i e^{t a_i}v_i$。有 $\xi>0,C<\infty$ 仅读 $d$ 及模型，使
$$
       \boxed{\quad
          \operatorname{Var}(X)
                   =\left.\frac{d^2}{dt^2}\log H(v(t))\right|_{t=0}
                   \le C n^{2-2\xi}.
       \quad}                                                        \tag{1}
$$
不要求底窗全部支在所选环上。没有把不同标签视为独立。固定空白比例内的环也可以用固定次二幂环覆盖。令权取简单函数再一致逼近即可对有界可测权用对数导数的版本。

## 跨越一次分割的概率母函数

记 $\mathcal Z(s,t)=H(v(s,t))$，其中某半径以内的一组标签用参数 $s$，半径以外另一组用 $t$，实际权任意。只要每份变动都满足 $F(v(s,t))\le1-d/2$，包括两种参数各自换零的三份表，分段 (3) 给
$$
        c\le \frac{\mathcal Z(s,t)\mathcal Z(0,0)}
                       {\mathcal Z(s,0)\mathcal Z(0,t)}\le C.
                                                                    \tag{2}
$$
其理由是内外两份 $H$ 在四个角落逐项抵消。等价地，内外两计数 $X_1,X_2$ 的联合实指数矩与两边际的乘积之比在同一固定正紧段。允许给两计数分别平移常数。该比较没有用到跨过的层数，也没有用到真实计数的分布尾部。

对一枚环的任意缩放 $|t|\le b$，若所列余量保持，两次分段把该枚环的 $H$ 单独分出来。它自身在 $o$ 附近有空盒，归一荷有界，故由一层估计 $1\le H\le C_d$。于是 $\mathcal Z(t)/\mathcal Z(0)\le C_d'$。这也给单环次数的指数尾。

## 若方差能按四倍增长

为使平方波动的尺度下可再倾斜，给底窗的剩余对数幅度作权。令
$$
      b(v)=\min\left(1,\log\frac{1-d/2}{F(v)}\right),\qquad
      V(n)=\sup b(v)^2\operatorname{Var}_v(X),
$$
上确界暂取 $F(v)<1-d/2$ 的非零底窗及至多 $n$ 枚环的全部上述测试。空窗计数零。每个单环在 $b(v)$ 范围内有上节的矩母函数上盖，故 $V(1)<\infty$，且 $V(2n)\le4V(n)$。若 $V(n)$ 有界，无须以下步骤。

若 $V(n)\to\infty$ 且 $\limsup V(2n)/V(n)=4$，沿该子列取上确界的逼近，将至多 $2n$ 枚环按半径分成两半，各至多 $n$ 枚。令
$$
        Y_i=\frac{b(v)}{\sqrt{V(n)}}\,(X_i-E X_i)
                                   \qquad(i=1,2).
$$
则
$$
        \operatorname{Var}Y_i\le1,\qquad
        \operatorname{Var}(Y_1+Y_2)\to4 .
$$
故两边方差都趋一，$E(Y_1-Y_2)^2\to0$。在任意固定 $|s|\le L$ 下用 $e^{sY_i}$ 改概率，等于把该一半标签剂量乘以 $e^{s b(v) a_j/\sqrt{V(n)}}$。新窗 $v'$ 的 $b(v')\ge b(v)/2$ 对充分晚的行成立。由 $V(n)$ 的定义，
$$
              \frac{d^2}{ds^2}\log E e^{sY_i}\le4
                      \quad(|s|\le L) .
$$
因此两个 $Y_i$ 在任何固定实参数下的指数矩有共同上盖。取联合弱极限，它是 $(Y,Y)$，$E Y=0$，$E Y^2=1$，全部固定指数矩传递，用稍大参数及 Cauchy 即可。

按 (2) 分别倾斜 $sY_1,-sY_2$，送至极限，
$$
               1\ge c\,E e^{sY}\, E e^{-sY}
                           \ge c(1+s^2)\qquad(s\in\mathbb R).
$$
末步取 $Y$ 和独立同律副本的差、用 $\cosh$ 的二次下盖。$c$ 与 $s$ 无关，矛盾。故有固定 $\xi>0$，在所有足够大 $n$ 有 $V(2n)\le 2^{2-2\xi}V(n)$。迭代并用单调性即得 (1)，因为原窗还有 $b(v)\ge c_d>0$。

同样按 (1) 在固定的 $|t|\le c_d$ 倾斜范围内积分，有
$$
   \log E e^{t(X-E X)}\le C t^2 n^{2-2\xi}.
                                                                    \tag{3}
$$
可适当缩小 $\xi$，例如使 $0<\xi<1/2$。这里没有证明次序最优或者归一中心极限定理。
