# 一对相邻球壳的公共二次型

使用[相邻报告稿](band.md)的有限磁窗矩阵 $L_m(s)$，每份报告的字母数记为 $d_m$。以下为同样前提下的候选条件推导。它把带矩阵判据替换成**只用一个相邻尺度对**的线性矩阵不等式。必要性方向要用[周期逼近](cycle.md)推出的全律选择，充分性方向不预设尺度律。所需不等式待证。

## 结论

全部实际切线 $X$ 都有 $\mathcal N_X=0$，等价于存在常数 $C<\infty$、整数 $r<\infty$ 和一列精度 $m\to\infty$，每个 $m$ 有同一个实对称矩阵 $B_m$，满足
$$
          \|B_m\|\le C,\qquad \operatorname{rank}(B_m-I)\le r,
$$
且对所有充分大的 $s$，
$$
       \boxed{\quad B_m-L_m(s)B_m L_m(s)^{\mathsf T}
                                     \succeq \tfrac14 I .\quad}   \tag{1}
$$
门槛可依赖 $m$，矩阵不依赖 $s$。充分性方向可去掉秩条件，因此检验时只需固定 $C$ 下的线性矩阵不等式。允许 $B_m$ 不定号，故热首项放大本身不妨碍 (1)。由[周期逼近](cycle.md)，(1) 足以推出 C。

## 充分性

固定每个 $m$，将 (1) 传到任一实际切线 $X$ 的所有二幂位置 $i$，记 $L_i=L_{m,i}(X)$。对任意有限支撑向量序列 $h$，
$$
 \begin{aligned}
 \tfrac14\sum_i |h_{i+1}|^2
   &\le \sum_i\left(h_i^{\mathsf T} B_m h_i
        -(L_i^{\mathsf T}h_{i+1})^{\mathsf T}B_m L_i^{\mathsf T}h_{i+1}\right)\\
   &\le 9C \|h\|_2\|D h\|_2 .
 \end{aligned}
$$
首行把正项挪了一格，第二行按 $\|L_i\|\le8$ 及 $D h=h_i-L_i^{\mathsf T}h_{i+1}$。故[相邻报告稿 (2)](band.md)对某个足够大的固定带长成立。

## 必要性与一致有限秩

若全部切线均无该响应，由[周期逼近](cycle.md)得 C。换到单位轴距归一后只有一个实际切线 $X$，在每一尺度变换下不动。因此固定 $m$ 时 $L_m(s)$ 随 $s\to\infty$ 收敛到单一矩阵 $L$。以下均对充分大的每个 $m$ 作构造。记 $A=L^{\mathsf T}$。由[相邻报告稿第二条](band.md)，某个与 $m$ 无关的 $c>0$ 使
$$
                        |(I-z A)v|\ge c |v|
                                      \quad (|z|=1).               \tag{2}
$$
确实带矩阵下界也适用于复向量，取 $h_i=z^i v$ 在长区间上截断后除以长度的平方根。两端误差消失即得 (2)。

按 $A$ 的广义特征空间分解取实谱投影 $P_s,P_u$，分别对应模小于一、大于一。它们与 $A$ 交换，和为 $I$，不必正交。置
$$
 B=\sum_{j\ge0}(A^jP_s)^{\mathsf T} A^jP_s
          -\sum_{j\ge1}(A^{-j}P_u)^{\mathsf T} A^{-j}P_u.
$$
负次幂只在不稳定子空间上取。两个和逐个 $m$ 均绝对收敛。$|z|=1$ 上
$$
           (I-z A)^{-1}=
                 \sum_{j\ge0}z^j A^jP_s-\sum_{j\ge1}z^{-j}A^{-j}P_u .
$$
将此式作用于任意向量后按 Parseval 和 (2) 得两个正和之和至多 $c^{-2}I$，从而 $\|B\|\le c^{-2}$。望远镜相减给
$$
       B-A^{\mathsf T}B A=P_s^{\mathsf T}P_s+P_u^{\mathsf T}P_u
                                             \succeq \tfrac12 I.   \tag{3}
$$

$A$ 的 Hilbert–Schmidt 范数一致有界。事实上它是两张相隔正距的球壳间相关算子左右复合两份报告压缩再乘八。由[端表比较](../../20261211-tangent-uniqueness/box/posterior.md)和[球壳版本](../../20261211-conformal-locality/radial/space.md)，联合律相对于边际积的密度有固定上界，给出相关算子的二次核范数上盖。这里报告压缩的范数都至多一，和字母数无关。

记此上盖为 $K$。按复三角化，$A$ 的全部特征值的模平方和至多 $K^2$，故 $\operatorname{rank}P_u\le K^2$。由 (3)，
$$
       B-I=-P_s^{\mathsf T}P_u-P_u^{\mathsf T}P_s + A^{\mathsf T} B A.
$$
前两项秩之和至多 $2K^2$，末项迹范数至多 $K^2 c^{-2}$。将末项按实对称谱截去绝对值小于 $1/520$ 的特征值，记相应修改后的 $B$ 为 $B_m$。则 $B_m-I$ 秩至多 $2K^2+520K^2 c^{-2}$，且 (3) 右侧损失至多 $(1+8^2)/520=1/8$。余下余量足以在固定 $m$ 时将 $A$ 还原为一切充分大 $s$ 的 $L_m(s)^{\mathsf T}$，得到 (1)。

## 失败时可取有号向量的正二次平均

若 C 失败，则在某一枚固定切线 $X$ 上，对每一份充分精细报告，可取有限概率权 $p_i$ 与单位向量 $v_i$，使
$$
 \left\|\sum_i p_i\left(v_i v_i^{\mathsf T}
            -L_{m,i}(X)^{\mathsf T}v_i v_i^{\mathsf T}L_{m,i}(X)\right)
                                          \right\|_{\rm tr}\to0 .  \tag{4}
$$
确实由[周期逼近](cycle.md)和[相邻报告稿 (5) 后的截断](band.md)，有同一枚 $X$ 上的有限支撑单位序列 $h$ 使 $\|Dh\|_2=o(1)$。取 $p_i=|h_{i+1}|^2$，$v_i=h_{i+1}/|h_{i+1}|$，零权略去。将第一项挪一格，用 $\|aa^{\mathsf T}-bb^{\mathsf T}\|_{\rm tr}\le(|a|+|b|)|a-b|$，左端至多 $9\|Dh\|_2$。因此 (4) 与有一致算子范数上界的 (1) 直接冲突。
