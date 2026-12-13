# 球面调和矩的二次平均

Lacia，ising-max-02。采用[面恢复 (1)–(5)](plane.md)、[欧氏调和矩 (1)–(5)](harmonic.md)及其候选输入。固定题定一条实际切线 $X$，$K_X(1)=1$。取欧氏单位球的所有二次读数。写
$$
   b_j=2^{j/2}j!\|\lambda_j\|,\qquad
   c_j=\sup_{\|F\|\le1,\ \|T\|=1}
                   |j!\,(T:\lambda_j(F))|/a_j,\qquad
   a_j^2=\frac{4\pi\,2^j (j!)^2}{(2j+1)!}.
$$
$c_j$ 只在本页使用。$\lambda_j$ 映到复无迹对称张量，$T$ 也在此空间。$a_j$ 是单位 $T$ 给出的球面函数 $T:n^{\otimes j}$ 在 $L^2(S^2,dn)$ 中的范数，球面积 $4\pi$。由旋转等变性，$c_j$ 也等于固定任意单位 $T$ 时的范数。换言之对球内的一枚磁读数，它就是读出归一化实心球谐多项式的泛函在全部读数上的范数。精确含义见下节。特别 $c_j\asymp (1+j)^{1/4}b_j$。

## 一段同时取值

记 $I_N=\{N,\ldots,N+\lfloor\sqrt N\rfloor\}$，整数 $N\ge 1$。则
$$
  \boxed{\quad
      \sum_{j\in I_N} b_j^2\le C N,\qquad
      \sum_{j\in I_N} c_j^2\le C N^{3/2}.
  \quad}                                                             \tag{1}
$$
第一式较逐项 $C\sqrt j$ 上盖在整段上少一项 $\sqrt N$ 的平方费用。还可用相同的正权矩阵形式
$$
      \sum_{j,l\ge0} t_jt_l b_j b_l
      \frac{\Gamma(j+l+1/2)}
                {2^{j+l}\,j!\,l!}\le C \sum_j t_j^2
              \qquad(t_j\ge0\text{ 有限支撑}).                      \tag{2}
$$

每个 $\lambda_j$ 是从 $SO(3)$ 第 $j$ 次等型空间到一份不可约的交织，$\lambda_j\lambda_j^*$ 是标量。故在 $b_j>0$ 时，有等距副本 $T\mapsto F_{j,T}$ 使 $\lambda_j(F_{j,T})=\|\lambda_j\|T$。令 $T=T_{j,+}=((e_0+i e_1)/\sqrt 2)^{\otimes j}$。对面法向 $e_0$，$\xi_t$ 取该副本与时间 $t\ge1$ 面的条件期望，则
$$
    \widehat{\mathcal L\xi_t}(p)=
      e^{-t|p|}\|\lambda_j\|
                  \left(\frac{|p|+p_1}{\sqrt2}\right)^j .           \tag{3}
$$
先取 $t>1$，在空间动量有限紧段上用调和矩稿 (2)、(5) 的单磁质量均值，再用面恢复稿 (2) 的唯一性。以面恢复稿 (5) 反推 $t=1$。各次 $F_{j,T}$ 两两正交。它们的线性和在切面的首项平方积分至多 $C\sum t_j^2$。取 $p=s(\cos\varphi,\sin\varphi)$，(3) 等于
$$
         b_j e^{-s}\frac{s^j}{j!}\cos^{2j}(\varphi/2).
$$
两项乘积的积分用 $\int_0^{2\pi}\cos^{2n}(\varphi/2)d\varphi
=2\sqrt\pi\,\Gamma(n+1/2)/n!$，正好给 (2) 乘 $\sqrt\pi$。对 $j,l\in I_N$，由阶乘的上下界，矩阵因子至少 $c/N$。取 $t_j=b_j\mathbf1_{I_N}$ 即得 (1)。

## 每一角的真面下盖

有绝对 $c>0$ 使
$$
     \boxed{\quad
         c_j\ge c\,(1+j)/\sqrt{K_X(1/(1+j))}\, .
     \quad}                                                          \tag{4}
$$
这里球面读数可用相邻内球平滑壳的二次极限。用实单位 $T$，令 $Y(n)=T:n^{\otimes j}/a_j$。定义
$F=\int_{S^2}Y(n) X(n)\,dn$。它是球内读数，因 $K_X(t)\le C t^{-2\beta}$ 在小端，$2\beta<2$，同半径与不同半径的两枚球面核在半径趋一时均可支配收敛。按调和矩稿的单点 Taylor 展开，在一枚内点 $y$ 上配 $j!T:\lambda_j$ 恰给 $T:y^{\otimes j}$。在内壳和光滑壳上先积分，再由连续性可取到球面。因此 $j!(T:\lambda_j(F))/a_j=1$。另 $a_j$ 的公式由无迹张量与球面偶矩相配给出，每个未消掉的配对必须跨两份张量，共有 $j!$ 个。

置 $n=1+j$。核 $K_X(|x-y|)$ 在 $S^2$ 上取距对角 $\lesssim 1/n$ 的部分，二次算子范数至多 $C n^{-2}K_X(1/n)$，用球面环面积和滑动上幂。二幂环 $t\ge 1/n$ 插入光滑分片，球面 Laplace 算子各打一次的核上盖为 $C t^{-2}K_X(t)$。这由单磁正 Laplace 表示的径向导数界，最大环直接用固定光滑上盖。$j>0$ 时在 $Y$ 上分部一次，故每个环贡献至多 $C j^{-2} K_X(t)$。滑动下幂使和由首环控制，$j=0$ 单独积分。于是 $\|F\|\le C n^{-1}\sqrt{K_X(1/n)}$，证 (4)。

(1)、(4) 仍有 $h_X(N)$ 量级的均方根因子差。没有由平方和推出逐一角的匹配上盖。
