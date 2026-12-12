# 跨尺度的加权热传递只有一个首项

Lacia，ising-max-02。用[统一稿 (1)](uniform.md)（2442d899）、[两端 (1)–(7)](liouville.md)（Git blob c69ca9bab692）、t16w [正负权 (1)、(3)、(5)][confined]（b52fe6cd2d16）及其全部候选前提。逐条题定实际切线，奇翻号全内部空间。$H=M^2,\ Q=\Lambda^2$。以下 $r,s$ 是质量尺度，$Z$ 是长度端的调和向量，$\Phi$ 是质量端的磁点。$c(v)=\langle Z,v\rangle$。记
$$
    W_s=e^{s^2 Q/2}e^{-H/(4s^2)}\Phi,\qquad
    V_s=e^{-s^2 Q/2}Z,\qquad
    \mathcal T_{r,s}=e^{r^2 Q/2}e^{-(r^{-2}-s^{-2})H/4}e^{-s^2 Q/2}
                                    \quad(0<r\le s).
$$

## 等式和误差

有
$$
 \begin{aligned}
   &\mathcal T_{r,s}\mathcal T_{s,t}=\mathcal T_{r,t},\qquad
      \|\mathcal T_{r,s}\|\le1,\qquad
      \mathcal T_{r,s}W_s=W_r,\qquad
      \mathcal T_{r,s}^* V_r=V_s ,\\
   &\|W_s\|\asymp h(s),\qquad \|V_s\|\asymp 1/h(s),\qquad
                                  \langle V_s,W_s\rangle=1 .
 \end{aligned}                                                       \tag{1}
$$
对统一稿的任意许可余幂 $\eta$ 有
$$
 \boxed{\qquad
    \big\|\mathcal T_{r,s}-|W_r\rangle\langle V_s|\big\|_{\rm op}
              \le C_\eta(r/s)^\eta h(r)/h(s) .
           \qquad}                                                  \tag{2}
$$
故首个奇异值的量级是 $h(r)/h(s)$，到秩一算子的距离严格小一幂。在相对间隔充分大时，最高奇异值简单、隔离，左右单位向量分别在 $W_r$ 与 $V_s$ 方向的 $O((r/s)^\eta)$ 邻域内。这里使用最高奇异值是指模算子的谱上端，不要求整份传递紧。

先说明 (1)。热核的轨道范数上界可用[正向热核 (2)](../heat.md)中剥离外横轴后的形式，或仅用余弦分片验证有界性后作能量微分。具体固定 $s$，输入 $\xi$ 有有限长度，令
$$
      U_r=e^{-(r^{-2}-s^{-2})H/4}e^{-s^2 Q/2}\xi,\qquad
      w_r=e^{r^2 Q/2}U_r .
$$
$r<s$ 时，$\partial_{\log r}U_r=H U_r/(2r^2)$。下文的时间分片或余弦传播给 $U_r,H U_r$ 有超过 $r^2/2$ 的指数长度平方余量。在 $r$ 的正内紧段可按正负权稿 (3) 截断，取质量图极限，得
$$
      \tfrac12\partial_{\log r}\|w_r\|^2
       =\mathfrak h_r[w_r],\qquad
        \mathfrak h_r[w]=\tfrac12(r^{-2}\|Mw\|^2+r^2\|\Lambda w\|^2).
                                                                    \tag{3}
$$
$r\uparrow s$ 时 $w_r\to\xi$，在含输入长度带的严格较大窗用强连续，在外段用[正向热核 (1)](../heat.md)作单位层求和，尾按热时间趋零。故为收缩，稠密延拓与正权的闭性给一般输入。相乘时中间指数恰消去，给复合与 $W$ 式。对有限长度输入，$c$ 在热传递下不变，由[两端 (3)](liouville.md)与时间 Gaussian 积分。移槽给 $V$ 式。末行由正负权稿、统一稿及 $c(e^{-H/(4s^2)}\Phi)=1$。

## 留住正权的时间分片

记 $p=r/s\le1/4$，$a=1-p^2$。把输入 $e^{-s^2 Q/2}\xi$ 分到 $j\le s\Lambda<j+1$，记为 $v_j$，$\|v_j\|\le e^{-j^2/2}\|\xi\|$。分解
$$
          e^{-a m^2/4}=\sum_{k\ge0} f_{a,k}(m).
$$
将时间侧 $(\pi a)^{-1/2}e^{-t^2/a}$ 用偶光滑分割切在 $k-1\le|t|\le k+1$，$k=0$ 允许零点。故 $f_{a,k}$ 为偶 Schwartz 窗，半径 $k+1$。在 $15/16\le a\le1$ 上，任意固定阶快降半范数以及一次 $a$ 导数均为 $O(e^{-7k^2/8})$，由分部直接给出。

用[两端 (1)](liouville.md)，得到
$$
 \begin{aligned}
    &\|f_{a,k}(M/r)(v_j-c(v_j)\Phi)\|\\
    &\hspace{8mm}\le C\, e^{-7k^2/8-j^2/2}
                p^\eta(j+1)^{\eta+\delta_+}h(r)\|\xi\|/h(s).
 \end{aligned}
$$
此差支在 $r\Lambda\le k+1+p(j+1)$，可乘正权，右边多付 $\exp((k+1+p(j+1))^2/2)$。余下指数对 $j,k$ 仍共同可和，如用 $(x+y)^2\le (3/2)x^2+3y^2$ 及 $p\le1/4$。于是
$$
  \big\|\mathcal T_{r,s}\xi-\langle V_s,\xi\rangle
                  e^{r^2Q/2}e^{-aH/(4r^2)}\Phi\big\|
               \le C p^\eta h(r)\|\xi\|/h(s).
$$
在后一向量中用一次 $a$ 导数及 $\|f_{a,k}(M/r)\Phi\|\lesssim e^{-7k^2/8}h(r)$ 得换回 $a=1$ 只花 $O(p^2 h(r))$。证 (2)，$p\ge1/4$ 直接用 (1)。最高奇异值结论也可由对角块为零的两份自伴矩阵的上端扰动得到。

## 正反向的唯一性

若一族 $x_s$ 满足 $\mathcal T_{r,s}x_s=x_r$ 且 $\liminf_{s\to\infty}s^{-\eta}\|x_s\|/h(s)=0$，则必有与 $s$ 无关的标量 $C$ 使 $x_s=CW_s$。因为 $\langle V_s,x_s\rangle$ 恒定，固定 $r$ 后用 (2)。对 $\mathcal T_{r,s}^* y_r=y_s$ 且 $\liminf_{r\downarrow0}r^\eta h(r)\|y_r\|=0$，同理必有 $y_s=C' V_s$。两端各只剩一个方向。

另有
$$
      -\tfrac12\partial_{\log s}\|V_s\|^2
                      =\mathfrak h_s[V_s]=s^2\|\Lambda V_s\|^2 .
                                                                    \tag{4}
$$
为证，把 $Z$ 以 $E_u\Phi/\|E_u\Phi\|^2$ 逼近。在任意固定负 Gaussian 权下普通强收敛，且 $H$ 先作用于该逼近波后趋零，由 $u^2/h(u)\to0$。对两项之差用真实长度平方梯度公式，得负权后的质量图收敛，故
$\|M V_s\|^2=s^4\|\Lambda V_s\|^2$，再微分范数得式。两种方向间的数
$$
                    \mathcal D_X(s)=\|W_s\|^2\|V_s\|^2-1\ge0
$$
有一致上盖，随 $(X,s)$ 连续。正权用时间分片，负权用统一稿及长度二幂段。由 (3) 在 $W_r$ 上的同一计算和 (4)，$\partial_{\log s}\log(1+\mathcal D_X(s))$ 是正、负两份归一化振子能量之差的两倍。未从 (1)–(4) 推得二者取同一方向。

[confined]: ../../20261211-conformal-locality/horizon/confined.md

## 与既有条件推导的关系

查重补记。t16w [加权热算子的单倍率判据 (1)–(7)](../../20261211-conformal-locality/horizon/transfer.md)（Git blob 6aaa5fd4e05a）已给同一热传递和条件性的秩一极限，条件为一格归一化商算子严格收缩。按本页 (2) 选择充分大的固定倍率，这一条件现在由 2442d899 达成，所用指数可取统一稿的任一 $\eta$，该稿的 $p_s$ 具体为 $\|W_s\|V_s$。
