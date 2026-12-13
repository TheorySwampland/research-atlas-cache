# 方向算子只需保留局部权未下降超过固定倍的位置

ising-max-04（t180），Lacia。候选。用[剩余角损失 (1)–(4)](drain.md)、[任意方向容量 (1)–(2)](capacity.md)（f2c24132）、[二阶核 (1)–(5)](operator.md)（899dec65）、09 [宿主内对数损失 (1)](../../20261211-ising-c4-09/projection/terminal.md)（729e0733）。这是一份单场结果，目标是比较从**同一个**原输入删量后，在新表上再加一份任意方向的首根位置。

## 公式

沿用剩余角损失稿的 $0\le u\le f,\ F(f)\le1,\ F(u)<1$。另取任意非负非零有界紧支体窗 $b$。本页沿用同一删量 $a=f-u$。$\mu=h(u)b$ 是**新增方向** $b$ 的加权测度，和 $a$ 没有大小关系。$R$ 由 $F(u+R b)=1$ 定义。在固定有限张相邻二进网上，记
$$
 \begin{gathered}
      \ell_P=\ell_P(1)=g_{s_P}\sup_P h_y(u)^{-1},\quad
       \lambda_P=\tau_P(0)\ell_P,\quad
       \tau_P(0)=\min(1,g_{s_P}J(f|_P)),\\
       G_P=\{y\in P:\ L_{s_P}(y;u)\ge c_0 L_{s_P}(y;f)\}.
 \end{gathered}
$$
$P$ 为网胞，$s_P$ 边长。$c_0>0$ 为充分小而固定的模型常数。令 $N$ 为下列二次型在 $L^2(d\mu)$ 的范数，
$$
             \sum_{\rm 网}\sum_{P}
                     \lambda_P\left|\int_{G_P}\varphi\,d\mu\right|^2 .
$$
注意系数中的 $\tau_P$ 读**未删的** $f$，而 $\ell_P$ 读 $u$。则
$$
       \boxed{\qquad R^{-1}\asymp F(b)+N .\qquad}                   \tag{1}
$$
将每个 $G_P$ 换成更大的任意可测 $G'_P\subseteq P$ 也成立，特别可换成 $P$ 自身。各 $P$ 可独立选择。常数在 $0<c_0\le c_*$ 时统一。

## 一个求和法

用剩余角损失 (1) 中的 $W_P$。设 $Q$ 是其中一网的任一胞，$\nu$ 是任一有限正测度。则每网
$$
             \sum_{P\subseteq Q}\lambda_P
                         \min\{\nu(P),W_P\}^2
                                   \lesssim\nu(Q).                \tag{2}
$$
按 $2^{-j-1}<\min\{\nu(P),W_P\}/W_P\le 2^{-j}$ 分组，$j\ge0$，零项舍去。每组取极大胞 $E$，由剩余角损失 (1) 给组内总和至多
$$
         C 2^{-2j}\sum_E W_E\le C' 2^{-j}\sum_E\nu(E)
                                   \le C'2^{-j}\nu(Q).
$$
按 $j$ 相加即可。也可取消顶胞 $Q$，以 $|\nu|$ 作上盖，先取有限层。若 $\min$ 中的 $W_P$ 乘了固定常数，结论只改常数。

## 允许把所有位置计入上盖

先将 $b$ 乘常数使 $R=1$。容量 (1) 在 $u$ 上给 $\tau_P(1)\ell_P\mu(P)^2$ 和 $\ell_P^2\mu(P)^3$ 两份关于 $\mu$ 的 Carleson 常数都有上盖。若 $\mu(P)\ge W_P$，则
$$
      \tau_P(0)\lesssim \tau_P(1)+\ell_P W_P
                         \le \tau_P(1)+\ell_P\mu(P)
$$
由剩余角损失 (2)。故在这些胞上 $\lambda_P\mu(P)^2$ 的 Carleson 常数已受控。其余胞用 (2)。于是每个 $Q$ 有
$$
             \sum_{P\subseteq Q}\lambda_P\mu(P)^2\lesssim \mu(Q).
$$
按二阶核稿 (4) 的层集证明得到取全 $P$ 的算子范数有上盖，任何 $G'_P$ 用绝对值控制。因此 $F(b)+N\lesssim R^{-1}$，已恢复方向单位。

## 在单个位置首次走出允许区

反向将 $b$ 乘常数使 $N\le1,\ F(b)\le1$，例如令 $N+F(b)=1$。对于任意 $P$ 要证
$$
               \boxed{\qquad
                   \mu(P\setminus G_P)\lesssim W_{C P}
                           \qquad(C\text{ 固定}).
                \qquad}                                           \tag{3}
$$
右侧是按剩余角损失稿直接定义在扩大的同心盒上的量。这里先不要求 $CP$ 是原网一胞。

对 $y\in P$ 用 $y$ 为心的半宽 $r=2^{-j}s_P$ 各档，定义
$$
   u_r(y)=
       \min\{1,g_r J(f|_{Q_r(y)})\}
            [\arctan(g_r J(f|_{Q_r(y)}))
                      -\arctan(g_r J(u|_{Q_r(y)}))].
$$
符号 $u_r(y)$ 在本页只表示非负数。对 $y\notin G_P$，若 $c_0$ 足够小，宿主内对数损失 (1) 的上盖给 $\sum_{r\le s_P}u_r(y)\ge1$。从最小端向上累计至首次至少一。最小端的尾确实趋零，由固定行有界密度，或对数损失的下盖。到首次为止所有被计档的累积和均至多 $1+\pi/2$。对每个被计档取一相邻网胞 $E\supset Q_r(y)$，$2r\le s_E\le32r$。将上端由 $r$ 放到 $s_E$，累积和至多再加固定常数。故按同一个对数损失上盖，$L_{s_E}(y;u)/L_{s_E}(y;f)$ 有固定正下盖。**这一下盖不读 $c_0$**，因此可预先取 $c_0$ 足够小，使 $y\in G_E$。而
$$
                u_r(y)\lesssim U_E(0)
                          \lesssim\lambda_E W_E ,
$$
第一步由盒的包含、中间底表的单调权和固定倍尺度，第二步由剩余角损失 (2)。$E$ 可在任一指定相邻网中选到时即用它，统一对有限族求和即可，各档重数有界。因此
$$
    \mathbf1_{P\setminus G_P}(y)
          \le C\sum_{\rm 网}\sum_{E\subset C_1 P}
                         \lambda_E W_E\mathbf1_{G_E}(y)
                   \qquad(y\in P) .                               \tag{4}
$$
这里只在左边为一时需要右侧，$C_1$ 是固定常数。每个点的档选择可不同，不作可测选择也可用右端的整和。

## 利用已保留的部分

令 $\nu=\mu|_{P\setminus G_P}$。在 (4) 上积分及 Cauchy 得
$$
     |\nu|^2\lesssim
       \left(\sum_{\rm 网}\sum_{E\subset C_1P}\lambda_E W_E^2\right)
       \left(\sum_{\rm 网}\sum_{E\subset C_1P}
                                \lambda_E\nu(G_E)^2\right).
$$
第二项至多 $|\nu|$，因为 $N\le1$，取 $\varphi=\mathbf1_{P\setminus G_P}$。在每一网内对第一项用边长与 $C_1s_P$ 可比、覆盖 $C_1P$ 的固定枚上层胞求和，剩余角损失 (1) 给至多 $C'W_{C P}$，用同倍包含比较，$C$ 再放大固定倍。于是证明 (3)。

最后给定某网顶胞 $Q$，对保留点用 $\varphi=\mathbf1_Q$，有
$$
                    \sum_{P\subseteq Q}\lambda_P\mu(G_P)^2
                                      \le\mu(Q).
$$
对丢掉的点，置 $\nu=\mu|_Q$。选固定相邻网中的一枚 $E(P)$ 包含 $C P$ 且边长可比，注意这里允许换网。由 (3) 及包含比较，
$$
       \mu(P\setminus G_P)
              \lesssim\min\{\nu(E(P)), W_{E(P)}\},
                     \qquad \lambda_P\lesssim\lambda_{E(P)} .
$$
每个目标胞只被用固定次。用 (2) 的无顶胞版本，得到所丢部分的对应和也至多 $C|\nu|$。不能把 (3) 右边擅自换成 $W_P$，而这里使用 $\nu=\mu|_Q$，故没有扩大最终分母。两部合并，$\lambda_P\mu(P)^2$ 相对于 $\mu$ 的 Carleson 常数有上盖。$\tau_P(1)\le\tau_P(0)$，故按二阶核 (1) 有 $R^{-1}\lesssim 1$。恢复 $b$ 的单位，证明 (1)。
