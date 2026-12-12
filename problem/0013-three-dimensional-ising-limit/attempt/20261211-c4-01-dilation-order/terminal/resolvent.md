# 分离两盒大磁荷的斜率反测

ising-01 · Lacia。候选。用[双窗单标矩阵 (1)–(2)](../polar/marker.md#结论)与[分离两盒 (2)](../rank/join.md#两盒的合并)。考察[强分枝条件 (1)](repulsion.md#尚需的上盖)可能失败时，沿每枚胞自己的剂量将磁荷退至清环可用范围。此时两枚斜率均不能达到最陡的单极点上盖。未排除两胞都以更平缓的方式增长。

## 一个同基矩阵估计

单场 $W$，两非空非负有界紧支体窗 $v_1,v_2$ 满足 $F(v_1+v_2)<1$，不先要求支撑分离。记
$$
 \begin{aligned}
       &J_i(t)=J_W(t v_i),\qquad 0<s_i\le1,\qquad q_i=J_i(s_i),\\
       &d_i=1-\frac{s_i(1-s_i)J_i'(s_i)}{q_i},\qquad
        p=J_W(s_1v_1+s_2v_2)-q_1-q_2,\\
       &k=1-\frac{M_W(s_1v_1+s_2v_2)}{M_W(s_1v_1)M_W(s_2v_2)} .
 \end{aligned}
$$
则 $0\le d_i\le1$，$0\le k<1$，且
$$
 \boxed{\quad
       (1-k)p\le
           \min(k,d_1)q_1+\min(k,d_2)q_2
                    +2(1-k+\sqrt k)\sqrt{d_1d_2q_1q_2}.
 \quad}                                                             \tag{1}
$$
特别保留 $\min(k,d_2)$ 中 $k$ 的系数一，允许只在第一枚上反测。

先对光滑窗取[双窗单标](../polar/marker.md#结论)的
$$
          T=\begin{pmatrix}A_1&Q\\Q^*&A_2\end{pmatrix},
                    \qquad b=\binom{b_1}{b_2}.
$$
$I-T$ 正定，因为各谱点由合窗根给出。这里 $I$ 为恒等算子。写
$$
       L_i=s_i^{-1} I-A_i,\qquad
         u_i=L_i^{-1/2} b_i,\qquad
          K=L_1^{-1/2}Q L_2^{-1/2},\qquad
          S=\begin{pmatrix}0&K\\K^*&0\end{pmatrix}.
$$
有 $\|u_i\|^2=q_i$，$J_i'(s_i)=s_i^{-2}\|L_i^{-1}b_i\|^2$。按 $I-T$ 的 Schur 补，
$$
       H=(I-A_1)^{-1/2} Q(I-A_2)^{-1/2},\qquad \|H\|\le1 .
$$
置 $C_i=(I-A_i)^{1/2} L_i^{-1/2}$，则
$$
        K=C_1 H C_2,\qquad 0\le C_i\le I,\qquad
        \|C_i u_i\|^2=q_i-(s_i^{-1}-1)\|L_i^{-1}b_i\|^2=d_i q_i .
                                                                    \tag{2}
$$
故两 $d_i$ 都在单位区间。另一方面
$$
           1-k=\det(I-K^* K),\qquad \|K\|^2\le k .
$$
行列式在此为迹类扰动的普通 Fredholm 行列式。确实用有限维压缩作正则化行列式之比，正则项在两侧相消，Schur 补即得前式。压缩沿两对角块各自增加，$T$ 在 Hilbert–Schmidt 范数收敛，$K^*K$ 在迹范数收敛，故可传递。$I-S$ 正定，故 $\|K\|<1$，$I-K^*K$ 的行列式因子皆在 $(0,1]$，得第二式。

以 $u=(u_1,u_2)$ 记直和向量。由同一矩阵上的磁标公式，
$$
       p=\langle u,[(I-S)^{-1}-I]u\rangle
         =2\Re\langle u_1,K u_2\rangle
                         +\langle S u,(I-S)^{-1}S u\rangle .
$$
奇次部分的首项绝对值至多 $2\sqrt{d_1d_2q_1q_2}$。余项按 $S$ 的幂级数分别估计。由 $K=C_1H C_2$，首尾两份 $C_i$ 分别留给 $u_i$。在奇次 $2j+1$，$j\ge1$ 时，中间算子为 $H C_2 K^*(K K^*)^{j-1} C_1 H$，其范数由 $\|K\|^{2j-1}$ 上盖，故交叉项绝对值至多
$$
                2\sqrt{d_1d_2q_1q_2}\, k^{j-1/2} .
$$
各偶次 $2j$，$j\ge1$ 的两项之和至多
$$
       k^{j-1}(\|K^*u_1\|^2+\|Ku_2\|^2)
            \le k^{j-1}\big(\min(k,d_1)q_1+\min(k,d_2)q_2\big).
$$
按几何级数求和即得 (1)。对有界紧支正窗以同一光滑正核磨光，首根前有固定试验余量，传递配分、磁荷和各自导数即可。

## 用于两个分离胞

令两枚胞支在半宽 $r_i$ 的最大范数球内，中心距 $R$。取固定充分小 $\epsilon>0$，满足
$$
          \max_i r_i/R\le\epsilon,\qquad
                     g(R)J_i(1)\ge\epsilon\quad(i=1,2).
$$
分别选 $s_i$ 使 $g(R)J_i(s_i)=\epsilon$。则存在统一的 $c>0$，使
$$
     \boxed{\qquad
               d_1 d_2\ge c\epsilon^4,\qquad
                     d_i\ge c\epsilon^4,\quad
                   \max(d_1,d_2)\ge c\epsilon^2 .
      \qquad}                                                       \tag{3}
$$
确实 $q_1=q_2=q$，由[两盒合并 (2)](../rank/join.md#两盒的合并)有
$$
              k\asymp\epsilon^2,\qquad p/q=2k(1+O(\epsilon^{c_1})).
$$
故 (1) 除以 $q$ 后左边至少为 $3k/2$。若两枚 $d_i$ 都至少是 $k/4$，已有乘积下盖。否则假设 $d_1<k/4$，右边前两项至多为 $5k/4$，故 $2(1-k+\sqrt k)\sqrt{d_1d_2}\ge k/4$，仍有乘积下盖。末两项用 $d_i\in[0,1]$ 即可。若改取 $c_0\epsilon\le g(R)q_i\le\epsilon$，$c_0>0$ 固定，则同样结论也成立，常数与小量门槛另依赖 $c_0$。

## 以单胞的谱写出

令 $\pi_i$ 为磁荷单腿表示的对称谱测度，
$$
          J_i(s)=\int_{[-1,1]}\frac{s}{1-s\lambda}\,d\pi_i(\lambda).
$$
则
$$
        d_i=\frac1{q_i}\int_{[-1,1]}
                 \frac{s_i}{1-s_i\lambda}
                      \frac{s_i(1-\lambda)}{1-s_i\lambda}
                                                    d\pi_i(\lambda).
                                                                    \tag{4}
$$
特别是 $d_i$ 的小量表示在该剂量所见的磁荷几乎全来自距离一远小于 $1-s_i$ 的谱点。对[同时发散集 (1)](peak.md#结论)中固定两枚分离极限位置，取趋向两位置的胞，原质量趋零，在上述固定 $\epsilon$ 的选取下必有 $s_i\to1$。由 (3)–(4)，两胞各有至少 $c'\epsilon^4$ 比例的当前磁荷来自
$$
                      1-\lambda\ge c'\epsilon^4(1-s_i).
$$
因为补集上 (4) 的末因子至多 $c'\epsilon^4$，全谱该因子至多一。任一与一有固定正距的谱段所占比例却趋零，由总原质量上盖。因此只靠距离一远小于 $1-s_i$ 的数枚或任意多枚极点把磁荷拉大不够。若磁荷在各退步剂量都由更宽的临界谱分布产生，本页尚无矛盾。

## 以不同的邻居重复检验

取[同时发散集](peak.md#结论)中的表。若 $v_n^*$ 为逐行各选一枚的窗，中心趋于 $x\in\operatorname{supp}\nu$，记 $I_n=|v_n^*|,\ J_n(s)=J_{W_n}(s v_n^*)$，$\pi_n$ 为其对称谱，则
$$
 \boxed{\qquad
       \forall Q>0,\quad J_n(s_n)=Q
              \ \Longrightarrow\ (1-s_n)/I_n\longrightarrow0 ,
    \qquad
       \forall L<\infty,\quad
           \pi_n([1-LI_n,1])/I_n\longrightarrow0 .
 \qquad}                                                           \tag{5}
$$
这里 $L\ge0$，$Q$ 取同一磁单位。第一式的 $s_n\in(0,1)$ 在充分晚时存在且唯一。

固定 $Q>0$ 和任意正整数 $k$。因 $\nu$ 无原子，$x$ 的任意邻域都有不同于 $x$ 的支撑点。可取 $k$ 个这样的点，用以 $x$ 为基点的距离逐个足够快下降。由[发散集稿的概率逼近](peak.md#再稀疏一层)可在每行各选一枚中心趋于指定点的邻胞，距离 $R_{j,n}$ 取它到当前主胞中心的最大范数距离。由共同滑动下幂和 $g_n(1)=1$，可在取点时保证充分晚时区间
$$
               [\epsilon/(2g_n(R_{j,n})),\ \epsilon/g_n(R_{j,n})]
                                 \qquad (1\le j\le k)
$$
两两不交，全部落在 $(0,Q)$。$\epsilon$ 是 (3) 的固定小常数。对 $J_n(s)$ 落在某一这样的区间时，将相应邻胞也调到同一磁荷。它的最终磁荷趋于无穷，且支撑半宽除以固定距离趋零。合窗首根前的条件由原表给出。故 (3) 给当前主胞 $d_n(s)\ge c'\epsilon^4$，常数与 $k,j$ 无关。

沿每份固定表，$J_n$ 严格递增，而且
$$
          \frac{d\log[(1-s)J_n(s)/s]}{d\log J_n(s)}
                             =-\frac{d_n(s)}{1-d_n(s)}\le0 .
$$
左边括号在 $s\downarrow0$ 时趋于 $I_n$。在上述 $k$ 段上积分，得
$$
            (1-s_n)Q/s_n\le I_n \exp(-c'\epsilon^4 k\log 2).
$$
先送 $n$ 再送 $k$ 即证第一式。于是 $J_n(1-I_n)\to0$，因为对任意固定 $Q>0$ 都有 $s_n>1-I_n$ 于充分晚时。最后在 (4) 前的单腿积分只取 $\lambda\in[1-LI_n,1]$，核下盖为 $1/[2(1+L)I_n]$，即得第二式。

沿上述选胞，另有 $1-F_{W_n}(v_n^*)=o(I_n)$，直接用 $J_n(1)\le I_n/(1-F_{W_n}(v_n^*)^2)$ 及最终磁荷发散。因此首根确实已进入 (5) 的谱带，仍须容许其磁荷权比原质量小很多的情形。

也可将 (5) 译为剂量导数的统一条件。对每个固定 $Q>0$，
$$
        \sup_{\substack{0<s\le1\\J_n(s)\ge Q}}
                         \frac{J_n(s)^2}{I_n J_n'(s)}
                                         \longrightarrow0 .
                                                                    \tag{6}
$$
取 $L>2/Q$，在 $\lambda<1-LI_n$ 部分，$s/(1-s\lambda)\le1/(L I_n)$，故磁荷贡献至多 $1/L$。在余下谱带以 Cauchy 给 $J_n(s)^2/4\le\pi_n([1-LI_n,1])s^2 J_n'(s)$，由 (5) 即证。
