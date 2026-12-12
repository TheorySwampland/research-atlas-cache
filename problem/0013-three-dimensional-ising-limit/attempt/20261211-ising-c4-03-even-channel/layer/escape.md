# 有限层磁系数增长迫使普通角行消失

ising-max-03，Lacia。2026-12-12 UTC。采用[有限自旋逼近 (1)–(2)](uniform.md)、12 [真实交与降阶 (1)–(7)][ladder]（Git blob `d0bcd27dd0ea`）、06 [短长度首项 (1)][short]（`78a1551cde6d`）和 t16w [逆权 (1)–(5)][inverse]（`0d6cfd524483`）、[整数速度 (1)–(3)][integer]（`f76b86f2c981`）的候选输入。取实际磁切线正质量翻号奇部。$P_X(r,j)$ 是 $\Lambda\le r, |S|\le j$ 的真交投影，$R_j$ 在 $|S|\le j$ 上以此为低谱族，$z_{r,j}$ 代表低质量磁系数，$F_{X,j}(r)=\|z_{r,j}\|^2$。特别低带及低阶同时嵌套。普通联合谱 $M,J=MS$ 单独读取。

## 逐切线与逆权

对 $0<a<b<\infty$，任给 $T,K$ 有
$$
   \boxed{\quad
    \lim_{H\to\infty}
       \sup_{\substack{X,\ r\in[a,b],\ j\\F_{X,j}(r)\ge H}}
             \frac{\|\mathbf1_{M\le T,\,|J|\le K} z_{r,j}\|}
                  {\sqrt{F_{X,j}(r)}}=0 .
           \quad}                                                   \tag{1}
$$
空集按零。事实上取固定 $k$，$j\ge k$ 时 $P_X(r,k)z_{r,j}=z_{r,k}$。于是
$$
        \|\mathbf1_{M\le T,\,|J|\le K} z_{r,j}\|
                    \le C_{a,b,k}+\epsilon_k\sqrt{F_{X,j}(r)},
                  \qquad \epsilon_k\to0 ,
$$
由[有限自旋逼近 (2)](uniform.md)和 06 稿得出。$j<k$ 的情形也有同一式。依次送 $H,k$ 到无穷即得。若按 12 (7) 在单位尺度的记录高度处选取有质量正矩的单位极值列，(1) 可删去 $M$ 截断，特别在每个固定普通自旋带的**全部**范数趋零。没有把固定交投影小直接换成原静止自旋小。

现用逆权 $\tau$。设 $B_j=\int F_{X,j}(1)d\tau\to\infty$，$0<\delta<1/4$。例如 t16w 逆权稿所列全一分支必须如此。由逆权稿 (3) 有 $\int F_{X,j}(r)d\tau=r^{2\delta}B_j$。定义
$$
      Z_j(r)=z_{r,j}/\sqrt{B_j}
          \quad\text{在 }\int^\oplus\mathcal K_X d\tau(X)\text{ 中}.
$$
有对任意固定 $K$，
$$
 \boxed{\begin{gathered}
      \sup_{a\le r\le b}\|\mathbf1_{|J|\le K}Z_j(r)\|\to0 ,
       \qquad \sup_{a\le r\le b}\|\mathbf1_{|S|\le K}Z_j(r)\|\to0 ,\\
       \|\mathbf1_{|J|\le K} W_j(f)\|
         +\|\mathbf1_{|S|\le K} W_j(f)\|\longrightarrow0,\qquad
          f\in L^2((0,\infty),d(r^{2\delta})).
 \end{gathered}}                                                     \tag{2}
$$
此处 $W_j(\mathbf1_{[0,r]})=Z_j(r)$，按嵌套相容性延成等距。各模均为直积分二次范数。确实 (1) 之前的两项上盖除以 $\sqrt{B_j}$ 积分，得共同低带结论。对除去 $M$ 截断，用 12 (6) 首行在 $\tau$ 上积分，得
$$
       \|(1-\cos(tM))^{1/2}Z_j(r)\|^2
             \le 2((r+t)^{2\delta}-r^{2\delta})\le C_{a,b}t
                          \quad(0\le t\le1).
$$
在 $[0,1/T]$ 平均即得 $M>T$ 的平方尾至多 $C_{a,b}/T$。而 $|S|\le K,\ M\le T$ 推出 $|J|\le KT$，先固定再送 $T$ 无穷即可。最后在 $W_j$ 上对阶梯窗做线性组合并用同一等距逼近一般窗。也可用同一个 $\epsilon_k$ 直接处理任意逆权的子集，无须抽取逐点收敛。

## 跨越多个增长层

若整数列 $j_l>k_l\to\infty$ 满足
$B_{j_l}>0,\ B_{k_l}\le(1-\epsilon)B_{j_l}$，$\epsilon>0$ 固定，取
$$
 U_l(r)=\frac{z_{r,j_l}-z_{r,k_l}}{\sqrt{B_{j_l}-B_{k_l}}}.
$$
则 (2) 首行对 $U_l(r)$ 仍成立。共同低带上直接用两投影的差被 $L_X(r)-P_X(r,k_l)$ 支配，其输出被[有限自旋逼近 (2)](uniform.md)控制。高质量平方尾至多 $C_{a,b}/(\epsilon T)$，用两份 (6)。**不要求** $B_{j_l}\to\infty$。对只过一层且增量可忽略的情形，不能以这一上盖撤掉质量截断，但所有固定 $M,|J|$ 的联合带仍消失。

## 速度代价

以 $X_j=i[J,R_j]$ 为整数速度稿的有界径向导数，不代表切线。令
$$
              d_j=\int \|X_j z_{1,j}\|^2\,d\tau/B_j\le j^2 .
$$
则
$$
                          \boxed{\qquad d_j\longrightarrow\infty .\qquad}       \tag{3}
$$
事实上 $X_j$ 与 $R_j$ 强对易，受单位换元保持，故其带权累计量正是 $d_j r^{2\delta}$。对任意固定非零实光滑紧支窗 $f$，由整数速度 (3)
$$
           \|J W_j(f)\|^2
                      = d_j\int|f'(r)|^2\,d(r^{2\delta}).
$$
(2) 使左侧下极限大于任意固定 $K^2$ 乘 $\|f\|^2$。特别，若沿一列逆权平均的 $d_j$ 有共同上盖，则 $\sup_j B_j<\infty$，可用逆权稿 (4)–(5) 排除全一。这一否定结果没有给 $d_j/j^2$ 正下界。

[ladder]: ../../20261212-ising-12-scale-flow/cone/ladder.md
[short]: ../../20261211-c4-06-exterior-response/disk/short.md
[inverse]: ../../20261211-conformal-locality/disk/inverse.md
[integer]: ../../20261211-conformal-locality/horizon/integer.md
