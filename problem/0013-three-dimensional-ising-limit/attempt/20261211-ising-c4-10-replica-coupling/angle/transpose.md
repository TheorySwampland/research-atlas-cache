# 对调两端后的近处熵费用

用[子集估计 (2)](subset.md)的单位和假设。这里仍只计算任意实场上的后验，最后再按实际配平协议平均。$F$ 是两层单位盒总量，$D_i^e=\operatorname{Cov}(F,\Xi_{i,e})$，$g_i=\min(D_i^X,D_i^Y)$。在当前图上设
$$
     p_i=\frac{D_i^Y}{\sqrt{(D_i^X)^2+(D_i^Y)^2}},\quad
     q_i=\frac{D_i^X}{\sqrt{(D_i^X)^2+(D_i^Y)^2}},\quad
     V_i=p_i\Xi_{i,X}-q_i\Xi_{i,Y}.
$$
方向系数在取协方差和三阶累积量时保持不变。记 $U_e=\sum_i v D_i^e$，$G=\sum_i v g_i$，$0<\alpha=1-2b/3<1$。记 $j\sim i$ 表 $\|x_j-x_i\|_\infty\le M h$，$M$ 为预先固定的常数，故关系对称。

## 逐条记录

有
$$
 \boxed{\quad
   \sum_i v D_i^e\sum_{j\sim i}v
        \left|\frac{\kappa(F,\Xi_{i,e},V_j)}{D_i^e}\right|^2
                 \le C_M\lambda_h U_e^{1-\alpha}G^\alpha .
 \quad}                                                            \tag{1}
$$
这一估计只需要当前盒宽的弱竖键条件。它分别控制每份磁标相对于未定权记录的漂移平方，没有除以另一层的响应。

证明。按测量层 $f$ 展开 $V_j$，记该分量的系数为 $w_j$，$\lvert w_j\rvert\le1$。用 $D_i$ 表 $D_i^e$，$D_j'$ 表 $D_j^f$，令 $s_j=|w_j|D_j'\le g_j$，$K_{ij}=\kappa(F,\Xi_{i,e},\Xi_{j,f})$。只须对
$$
            \sum_i\sum_{j\sim i}v^2\, |w_j|^2 K_{ij}^2/D_i
$$
给出 (1) 的上盖。

**$s_j\le D_i$。** 固定 $j$，若 $s_j=0$ 则跳过。按
$$
                     2^n s_j\le D_i<2^{n+1}s_j,\qquad n\ge0
$$
分组。用三阶对称性，把 $j,f$ 当作[子集 (2)](subset.md)的被标站，把本组 $i,e$ 当成受测集合，受测权取一。集合体积比至多几何常数，所需对数因子至多 $C(1+n)$，因为 $s_j\le D_j'$。这一组对固定 $j$ 的贡献，外面的 $v$ 暂不计，至多
$$
      \frac{|w_j|^2}{2^n s_j}\,
          C_M\lambda_h(1+n)(D_j')^2
             =C_M\lambda_h(1+n)2^{-n}s_j .
$$
对 $n,j$ 求和得到 $C_M\lambda_h G$。这一步避免用很小的 $D_i$ 单独作两次除法。

**$s_j>D_i$。** 固定 $i$，置 $\bar g_i=h^{-3}\sum_{j\sim i}v g_j$。按
$$
                   2^n D_i<s_j\le2^{n+1}D_i,\qquad n\ge0
$$
分组。此时受测权仍是 $w_j$，体积比至多 $2^{-n}\bar g_i/D_i$。用[子集 (2)](subset.md)本来的方向，每组对固定 $i$ 的贡献至多
$$
         C_M\lambda_h(1+n)2^{-n\alpha}
                              D_i^{1-\alpha}\bar g_i^\alpha .
$$
求和，并由 $\sum_i v\bar g_i\le C_M G$ 及 Hölder 给出 (1) 右侧。两层分别施用，合并时用 $G\le U_e$，证毕。

## 原记录上的结论

使用[原时钟](../clock/window.md)的物理密度。$A=E F^2$，$J(t)=A^{-1}E G$。当前竖键密度至多 $t$。故只要 $t\lambda_h\le c_M$，便有
$$
 \boxed{\quad
  A^{-1}E\sum_i v D_i^e\sum_{j\sim i}v
        \left|\frac{\kappa_t(F,\Xi_{i,e},V_t(j))}{D_i^e}\right|^2
                     \le C_M\lambda_h J(t)^\alpha .
 \quad}                                                            \tag{2}
$$
这里用了 $E U_e\le A$。由于 $E_t F=0$ 且 $\operatorname{Cov}_t(F,V_t(j))=0$，左侧分数正是该层标记相对真记录的创新增漂密度。若选择 $h=h(t)$ 满足 $t\lambda_h\asymp c_M$，则 $t\ge1$ 时在这一部分的总费用至多
$$
                         C_M\int_1^T J(t)^\alpha\,\frac{dt}t .
                                                                    \tag{3}
$$
该结论针对每个选档仍大于或等于粗格距的时刻。常数对整数倍率一致。若 $J(t)\le C t^{-\eta}$，任意 $\eta>0$ 即给这部分的统一可积性。这里的真记录指未定权配平记录，并非布朗参考律。也不能把 (2) 中每个 $D_i^e$ 换成另一层的响应。需要处理的有更远处的漂移以及两层对数响应差自身的费用。
