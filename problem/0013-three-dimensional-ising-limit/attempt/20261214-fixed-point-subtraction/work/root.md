# 纯化向量相加时相对熵平方根的无维数界

本页是矩阵不等式，后续用于[不同楔的叠加](sector.md)。以下给直接证明，不作首创性判断。

## 1　结论

设 $\sigma$ 为有限维忠实密度矩阵，$A$ 是任意有相同行数的复矩阵，视为纯化向量。写 $|A|_2^2=\operatorname{Tr}AA^*$。定义
$$
 E_\sigma(A)=|A|_2^2\,D(AA^*/|A|_2^2\Vert\sigma),\qquad E_\sigma(0)=0,
$$
对数底为 $e$。对一切同形 $A,B$ 有
$$
 \boxed{\quad
    \left|\sqrt{E_\sigma(A+B)}-\sqrt{E_\sigma(A)}\right|
       \le\sqrt{E_\sigma(B)+(2+\log 2)|B|_2^2} .
       \quad}                                                     \tag{1}
$$
特别地，$A$ 若为 $\sigma$ 的任一纯化，则向量扰动 $t B$ 至多付 $t^2$ 乘右侧平方，不损失 $\log(1/|t|)$。这对无统一矩阵阶数的调节也成立。

## 2　交叉项里的大对数只要付一次

先设 $A$ 行满秩，右侧可补零列。在左右奇异基上写 $A=\operatorname{diag}(\sqrt{\lambda_i})$ 后接零列。设 $\lambda_i$ 降序，补列的 $\lambda_j$ 置零。令 $\rho=AA^*/|A|_2^2$，$\mu_i=\lambda_i/|A|_2^2$。有
$$
     \boxed{\quad
     \sum_{ij}|B_{ij}|^2\log_+\frac{\lambda_j}{\lambda_i}
                      \le E_\rho(B)+(\log2)|B|_2^2 .
            \quad}                                                 \tag{2}
$$
其中 $\log_+0=0$。设 $|B|_2=1$，记 $p_k$ 为 $BB^*$ 的降序本征值。令 $d_i=-\log\mu_i$，零特征值取无穷。删去 $d_i<t$ 的前 $m$ 行和前 $m$ 列，删掉的矩阵秩至多 $2m$。由最佳低秩逼近，留下部分的平方和至少 $\sum_{k>2m}p_k$。于 $0<t<\infty$ 积分得
$$
   \sum_{ij}|B_{ij}|^2\min(d_i,d_j)
      \ \ge\ \sum_k p_k d_{\lceil k/2\rceil}
      \ \ge\ -\sum_k p_k\log p_k-\log2 .
$$
最后一步用 $\mu_i/2$ 每项重复两次所得的概率，零项照常略去。由 $d_i-\min(d_i,d_j)=\log_+(\lambda_j/\lambda_i)$ 得 (2)。

## 3　沿直线的上二阶导

记 $f(t)=E_\sigma(A+tB)$，$P=AA^*$，$L=BA^*+AB^*$，$u=\operatorname{Tr}P$。先在 $t=0$ 微分，得
$$
     f''(0)=2 E_\sigma(B)-2 E_\rho(B)
              +\operatorname{Tr} L\,D\log_P[L]
                    -(\operatorname{Tr}L)^2/u .                    \tag{3}
$$
为核对系数，$\operatorname{Tr}P\log P-u\log u$ 的一次微分为 $\operatorname{Tr}(\log\rho)\,dP$，而 $P''=2BB^*$。设
$$
        c_{ij}=\frac{\log\lambda_i-\log\lambda_j}{\lambda_i-\lambda_j}
$$
在相等处取连续值，只对正特征值使用。对数的分差公式亦可直接积分 $(P+s)^{-1}L(P+s)^{-1}$ 得到。于是
$$
 \begin{aligned}
   \operatorname{Tr} L\,D\log_P[L]
      &=\sum_{i,j\le\operatorname{rank}A}
           c_{ij}\left|\sqrt{\lambda_j}B_{ij}
                         +\sqrt{\lambda_i}\overline{B_{ji}}\right|^2\\
      &\le 2\sum_{i,j\le\operatorname{rank}A}
             (2+\log_+(\lambda_j/\lambda_i))|B_{ij}|^2.
 \end{aligned}
$$
这里分别用 $c_{ij}\sqrt{\lambda_i\lambda_j}\le1$ 和
$c_{ij}\lambda_j\le1+\log_+(\lambda_j/\lambda_i)$。对混合项若直接将整份平方上盖为两平方和的两倍，就会多出无法由 (3) 消掉的一份大对数。

套用 (2)，在任何行满秩点有
$$
       f''(t)\le 2 H,\qquad H=E_\sigma(B)+(2+\log2)|B|_2^2 .        \tag{4}
$$
若 $A$ 行满秩，只有有限个实点可能例外。$f$ 在这些点有连续的一阶导数，因为奇异值函数 $s^2\log s^2$ 在零点延为 $C^1$，可对自伴分块矩阵 $\left(\begin{smallmatrix}0&A+tB\\(A+tB)^*&0\end{smallmatrix}\right)$ 取迹，用多项式同时逼近函数与导数。$u\log u$ 在整矩阵为零时也如此。因此 $f(t)-Ht^2$ 在整条直线上凹。一般 $A$ 可先补足列，再用行满秩矩阵逼近，有限值凹性通过逐点极限。由非负性
$$
        0\le f(s)\le f(t)+f'(t)(s-t)+H(s-t)^2
$$
对任意实 $s,t$ 成立，故 $|f'(t)|\le2\sqrt{Hf(t)}$。对 $\sqrt{f+\epsilon}$ 积分再送 $\epsilon\downarrow0$，得 (1)。

## 4　局域代数

对真空 $\Omega$ 与局域代数 $M$，记
$$
 E_M(v)=\|v\|^2D_M(\omega_{v/\|v\|}\Vert\omega_\Omega),\qquad E_M(0)=0.
$$
若 $M$ 可从内部以有限矩阵因子作有界强星逼近，真空分离，则 (1) 对 $E_M$ 仍成立，条件为右边和一个端点有限。确实，对每一内部因子 $N$ 可把所涉有限个向量的重数槽压到有限维。由相对熵的变分表，$E_M=\sup_N E_N$。所需性质是任何有限算子表可同时逼近，因子序列不必嵌套。对本题可用[分片时切片 (2)][slice]和[楔与盘 (1)、(5)][wedge]，下一页也给变分验证。取上确界时先固定不等式方向，将右侧两份 $E_N$ 同时放宽到 $E_M$ 即可。

特别地，$\sum_j v_j$ 若有
$$
     \sum_j\sqrt{E_M(v_j)+(2+\log2)\|v_j\|^2}<\infty ,
$$
则和向量的相对熵有限，且平方根的截断误差由相应尾和控制。先对有限和用 (1)，再由内部矩阵的连续性对余项取下极限。此结论只涉及固定参考态。把参考真空与待测向量交换没有同样的推理。

[slice]: ../../20261211-ising-c4-02-entropy/seam/slice.md
[wedge]: ../../20261211-ising-kac-fold/modular/wedge.md

