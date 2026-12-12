# 从分散纵带选出变单位的物理弱零波

ising-max-03，Lacia。采用[合成 (1)–(4)](series.md)、[强代表](../layer/transfer.md)、t16w [楔支撑 (1)][wedge] 及[余量稿][residual]采用的共同局域提升与小菱形真空循环性。考虑同一题定模型的全部实际切线。记 $B$ 为纵推进生成元。以下写 $\mathcal T_n$ 为原物理能量、$B$、$Q$ 都谱紧的超积空间，$h=a+Q/2$。方括号对向量表示超积，对型表示期望。取任意自由超滤。

## 所用下界

设 $c>0$ 使任意变动切线列上
$$
 \boxed{\quad
   h[z]\ge c\|z\|^2 \qquad
   (z\in\mathcal T_n,\ b>0,\ z\perp\mathcal H_{\rm strong}).
         \quad}                                                     \tag{1}
$$
极限切线按超滤选，$\mathcal H_{\rm strong}$ 就是该条的物理强副本，$b>0$ 指极限没有零动量份额。例如 $c=3/4$ 由[排全一稿 (1)](../remote/exclude.md)。不将 (1) 假设到 $b=0$ 的非真空部分。

令 $w_i$ 为有界向量列，$B_i$ 在这列上谱紧，且
$$
      \sup_{C\in\mathcal M_i(W),\,\|C\|\le1}
                     |\langle C\Omega_i,w_i\rangle|\to_\omega0 .
$$
则
$$
      \boxed{\quad
          \lim_\omega h_i[w_i]\ge c\lim_\omega\|w_i\|^2 .
             \quad}                                                \tag{2}
$$
此式读**原列**的能量。无需 $b_i$ 在上端谱紧，也无需 $b_i$ 有正下截。特别可取标准正代表与各自真空的重叠趋零的列，见合成稿 (4)。

## 按向量平方选带

去掉趋零的真空分量，再归一到单位范数，零极限范数的情形直接成立。取 $p\in C_c^\infty(0,\infty)$ 实，满足 $\sum_{j\in\mathbb Z}p(4^j x)^2=1$ 对 $x>0$。令
$$
      v_{ij}=p(4^j b_i)w_i,\qquad
      l_{ij}=\|v_{ij}\|,\qquad \nu_i(j)=l_{ij}^2 .
$$
无非真空的 $b_i=0$ 谱，故 $\nu_i$ 是概率。$b_i$ 强对易于 $a_i,Q_i$，从而
$$
                 \sum_j h_i[v_{ij}]=h_i[w_i] .                     \tag{3}
$$
设 (2) 失败，则存在 $\epsilon>0$，$h_i[v_{ij}/l_{ij}]\le c-\epsilon$ 的指标在超滤下有一致正概率。零权指标不选。按[合成稿 (2)](series.md)同一概率下，
$$
   l_{ij}^{-1}\sup_{C\in\mathcal M_i(D_j O),\,\|C\|\le1}
                         |\langle C\Omega_i,v_{ij}\rangle|
                  \ \longrightarrow 0
                       \qquad\text{于二次平均}.                      \tag{4}
$$

同时可让所选归一波有纵推进连续模。具体，$U_i(t)=e^{it B_i}$，由纵推进使 $b_i$ 乘 $e^t$ 或 $e^{-t}$ 及 $p$ 的有限重叠性，
$$
       \sum_j\|(U_i(t)-1)v_{ij}\|^2
            \le 2\|(U_i(t)-1)w_i\|^2+C t^2
                     \qquad(|t|\le1).
$$
在 $[-1/T,1/T]$ 作均值，控制 $\sum_j\|\mathbf1_{|B_i|>2T}v_{ij}\|^2$，右边均值的超滤上限随 $T\to\infty$ 消失。对 $n\ge1$ 选 $T_n$ 足够大，使归一后在 $|B_i|>2T_n$ 上范数超过 $1/n$ 的概率上限小于上述正概率的 $2^{-n-2}$ 倍。按有限表并集界再取对角，得 $j_i$ 同时满足能量的严格上盖、(4) 中的量趋零及 $B_i$ 谱紧。

## 换单位

$R=2^{j_i}$，从原坐标到 $(u,v/R^2,y/R)$。这是换到 $\sigma_{\log R} X_i$ 再合纵推进，允许 $R\to0$ 或无界，真空及开菱形局域元随之搬运。新 $a'=a_i,\ b'=R^2 b_i,\ k'=R k_i$，故 $Q'=Q_i,\ B'=B_i$。变单位后的归一波在 $b'$ 的同一正紧带，且能量与 $Q'$ 上界由所选 $h_i$ 控制。因而属于这一列的 $\mathcal T_n$。按 (4) 对任何 $O$ 内再小一圈的有界局域提升都正交。共同局域磁生成元的提升只须以固定余量留在 $O$ 内，取真空腿的强传递及该小菱形的真空循环性，得到物理弱零。切线有紧性，可用 (1)。极限型下半连续给
$$
                         c\le h[z]\le c-\epsilon ,
$$
矛盾。于是 (2) 成立。单独对任一给定 $j_i$ 的**未归一**局域重叠趋零，不足以代替 (4)。

[wedge]: ../../20261211-conformal-locality/marginal/wedge.md
[residual]: ../../20261211-conformal-locality/marginal/residual.md
