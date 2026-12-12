# 第二奇模态与热响应的下幂界

沿用[热秩一](rank.md)的全尺度前提。令 $d=g_R/g_r$。存在统一 $\gamma>0$ 使
$$
              \boxed{\quad
          c\,d^2 (r/R)^{1-\gamma}
                       \le P(r,R)\le C\,d^2(r/R)^\gamma .
                \quad}                                              \tag{1}
$$
上界见[偶图样稿 (3)](even.md)。下界来自奇奇传递中单副本奇空间的二阶外幂。

## 任意两条奇腿的行列式

取支撑于 $B_r$ 的两枚奇函数 $f_1,f_2$，外侧 $B_{R-1}^c$ 的两枚奇函数 $h_1,h_2$。写 $M_{ij}=E[f_i h_j]$。有
$$
              |\det M|\le C P(r,R)(r/R)^\gamma
                         \prod_{i=1}^2 E|f_i|\,E|h_i|.             \tag{2}
$$
确实，
$$
          Y_f=(f_1(\sigma)f_2(\tau)-f_2(\sigma)f_1(\tau))/\sqrt2
$$
是[双副本奇奇函数](cone.md)，对 $Y_h$ 的配对为 $\det M$。它与所有 $\mathcal I f$ 型函数正交，因为对单独一份的整体翻号变号。传递保持此性质，而奇奇收缩中的标准外窗 $b_N$ 属于 $\mathcal I$ 的像。因此在[奇奇收缩 (1)](contraction.md)中系数为零。两端各留固定倍数缓冲，使用[图样密度](../fk/mixing.md)做一次到二次范数的平滑，如同[热秩一](rank.md)的证明，即得 (2)。

特别地，单副本奇空间的条件期望从内到外，在二次范数中的前两枚奇异值满足
$$
                    s_1\asymp d,\qquad s_2\le C (P(r,R)/d)(r/R)^\gamma .
$$
行列式用一对左右奇异向量即可。第一项的上界来自[相对混合](../fk/mixing.md)，下界可取两端各一个尺度相应的归一磁体窗，利用二点比较及行和界。无限外面可先投影到分隔面，奇异值问题仍有限维。

## 用原格二点读取热主项的最小可能大小

取内点 $0,re_1$，外点 $Re_1,-Re_1$，取各自自旋作测试。先将两内点分别投影到共同的 $\partial B_{2r}$，将两外点分别投影到 $\partial B_{\lfloor R/2\rfloor}$。每个跨区二点不变，条件磁化绝对值分别至多 $C g_r,C g_R$，由正边界上盖。因此 (2) 在 $R/r$ 大时给出
$$
           q_R(q_{R-r}-q_{R+r})
                      \le C P(r,R)(r/R)^\gamma q_r q_R .           \tag{3}
$$
这里行列式取绝对值，$q_n=G(0,ne_1)$。由格反射正性，轴向序列 $q_n$ 非增且凸。固定大整数 $K$ 使 $q_{KR}\le q_R/2$，用滑动幂即可。比较 $[R-r,R]$ 与 $[R,KR]$ 上割线得
$$
                q_{R-r}-q_{R+r}
                       \ge q_{R-r}-q_R\ge c(r/R)q_R .
$$
代回 (3) 即为 (1) 下界，固定倍径按[分离稿](separation.md)补齐。

这给出严格的双向滑动界，若仅形式上写 $G(x)\sim |x|^{-2\Delta_\sigma}$、$P(1,R)\sim R^{-\Delta_\varepsilon}$，则为 $2\Delta_\sigma<\Delta_\varepsilon<2\Delta_\sigma+1$。本页没有预设或推出这两个指数的存在。
