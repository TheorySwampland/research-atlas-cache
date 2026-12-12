# 标记分量的变动，保留实际前缀

ising-10，Lacia。用[同一末端标记 (3)–(8)](ballot.md)、[平局读数 (2)](tie.md)与[原格实现 (3)–(6)](selection.md)。本页估计实验的**最后一层**，此前有任意多个门。对每个深度各自用同一构造，允许辅助振幅任意大。有限式是直接的正性比较，连续上盖采用上述候选输入。未证 C。

## 结论

用第 $j$ 层作树根，取 $L=X$ 或 $Y$ 的远根实验。已抽前 $j-1$ 个标签形成历史，记为 $\mathcal B$。在所抽标记叶到树根的路上，顶层的路上子点为 $i$。设顶层有 $k$ 个热子，集合为 $I$。$H$ 是远根所在的并图分量。对任何固定历史 $\gamma$，将所有 $H$ 内叶号取作同一实数 $t\in[-1,1]$，其它分量的公平号固定。写
$$
 U_\gamma(t)=\frac{\lambda}{\Lambda\sqrt{k-1}}
              \sum_{l\in I\setminus\{i\}} h_l R_{D_l,\gamma}(s(t)),
        \qquad \Omega_\gamma=\frac{U_\gamma(1)-U_\gamma(-1)}{2}.
$$
这里 $0\le h_l\le1$，$\Lambda$ 是顶层辅助参数，$\lambda>0$。$k=1$ 时二者均为零。$U_\gamma$ 非减，$2\Omega_\gamma$ 正是全变差。用于[抛币稿](coin.md)的实线性组合时逐项取变差，再按系数绝对值加总。

以 $x_\beta,y_\beta$ 表[格距稿 (1)](selection.md)或[抛币稿 (1)](coin.md)给出的两种磁荷。按格距稿中任一类的几何平均及极限顺序，有
$$
 \boxed{\quad
  \limsup E_L\left[\mathbf1_{\mathcal B=\beta}\Omega_\gamma\right]
    \le C_g\lambda\big(x_\beta x_\gamma+y_\beta y_\gamma\big).
 \quad}                                                          \tag{1}
$$
$C_g$ 只需共同外窗、两条切线的二点量与紧支磁荷的范数。特别取 $\gamma=\beta$、$\lambda_\beta\le1/\max(x_\beta,y_\beta)$，再按实际前缀选取相应的门参数，则
$$
                        \limsup E_L\Omega_{\mathcal B}\le2C_g.     \tag{2}
$$
不付辅助振幅、历史深度、前缀个数或本层槽数。没有声称每个固定前缀条件下的期望一致有界。对 $\mathcal B=\beta$ 条件化还须除以本层号的历史质量。

## 在换色前保留前缀

先取有限图，根为 $o$。不除结点归一化常数，写 $M_o=\sum_{|\alpha|=j} E[\sigma_oT_\alpha]$，假设正。回到[末端标记稿 (7) 的证明](ballot.md#有标记的实验)中尚未把选中叶移到第一电流的记录，取奇表 $D$，无源和 $o\triangle D$ 源的合并图。固定图及 $H$ 外的所有公平分量号。对一枚奇子读数 $R$ 记
$$
       \Delta_H R=(R(s(1))-R(s(-1)))/2\ge0.
$$
在抽路实验中，对指定路上子 $i$ 只要求其历史等于 $\beta$，最后一号不限制。把路上叶在这棵子树内加总、对共同插值号 $t$ 积分，得到 $k^{-1}\Delta_H R_{D_i,\beta}$。事实上 (5) 所给导数的路权乘积恰好在每一个内层消去，最后一号加总后顶门只留 $1/k$。旁枝的 $\Omega_\gamma$ 不读抽到的 $t$，因而可以在同一式中保留。所有门的导数非负，故可丢掉系数 $h_l$ 得
$$
 \begin{aligned}
  M_o E_o[\mathbf1_{\mathcal B=\beta}\Omega_\gamma]
  &\le\sum_{D:\ k\ge3}
      w(D) K(o\triangle D)\frac{\lambda}{k\Lambda\sqrt{k-1}}\\
  &\qquad\times E^{\varnothing,o\triangle D}
      \sum_{i,l\in I,\ i\ne l}
          (\Delta_H R_{D_i,\beta})(\Delta_H R_{D_l,\gamma}).
 \end{aligned}                                                    \tag{3}
$$
$E^{\varnothing,o\triangle D}$ 含外分量号的平均，$K$ 是原自旋矩。

给 $H$ 一枚独立公平号 $\xi_H$，其余分量号记为 $\xi$ 的相应坐标。对 $R_i,R_l$ 各写成端点平均 $A$ 加 $\xi_H\Delta_H R$。$A_i,A_l$ 都是外分量号的递增奇函数，即使某些叶共用同一分量号也成立。故给定并图有
$$
      E_\xi [(\Delta_H R_i)(\Delta_H R_l)]
               \le E_\xi [R_i(\xi)R_l(\xi)] .                      \tag{4}
$$
此处保留**整枚前缀读数**，不将其导数换成逐层最坏的 $2/(3k)$，否则小历史的代价会放大。

## 重新按两电流分配

用 (4) 后在两枚指定奇子中展开 $R$。对给定并图作换色，第一份电流带这两个子树选出的有号叶，第二份带远根和剩下的叶号。因此恰给[格距递推 (3)](selection.md)中的两枚 $Q$ 槽、$k-2$ 枚 $P$ 槽、其余 $D$ 偶槽，远根在第二份自旋。记 $d=k-1$，则 $w(D)/k$ 在顶门的标量权正是 $m_d\Lambda^d$，因 $m_{k+1}/k=m_{k-1}$。几何平均后，令 $U,C$ 如该稿 (3)，$W_\beta,W_\gamma$ 是相应历史的 $W_g$，则右侧在除过全部单结点常数后等于
$$
  \frac\lambda Z E\tau_o
        \sum_{\substack{d\ge2\ {\rm even}\\d+1\le N}}
        \frac{t_{N,d+1}\,m_d \Lambda^{d-1}}{\sqrt d\,(d-1)!}\,
                W_\beta W_\gamma U^{d-1} C^{N-d-1}.                \tag{5}
$$
两个指定孩子有序，故分母为 $(d-1)!$。$E\tau_o$ 在这里表示对后面整个表达式插入 $\tau_o$。左侧 $M_o$ 同样除以所有结点常数，已经归一的实验不变。

现在送远并按相应层的磁单位换算。按[一层验证](selection.md#一层几何平均的验证)，$W_\beta,W_\gamma$ 在第一份自旋中，$U$ 在第二份自旋中，$C$ 可换为一。令 $V=pX(g)+qY(g)$ 是当前的辅助输入，$H_\Lambda(z)=e^{\Lambda^2z^2/2}$。$N$ 送无穷以后，$M_o$ 换算后的极限为一，$Z$ 的极限为 $E H_\Lambda(V)$。两枚 $W$ 给
$$
              x_\beta x_\gamma E X(g)^2+
                           y_\beta y_\gamma E Y(g)^2 .
$$
其余部分是第二份自旋的磁荷。对 $d$ 偶有
$$
    \frac{m_d}{\sqrt d}=\frac{(d-1)!!}{\sqrt d}\le (d-2)!! .
$$
用 $(d-1)!!^2\le d!!(d-2)!!$ 的高斯矩 Cauchy 界。因为 $p,q\ge0$，所有 $V^{d-1}$ 的磁荷非负，可按[热权 (1)–(2)](../energy/response.md)的多数版本上盖级数，得到
$$
 \frac{\mathcal L_L [\Lambda H_\Lambda(V) J_\Lambda(V)]}
      {E H_\Lambda(V)}
      \le C_g\frac{E[H_\Lambda(V)\Lambda |J_\Lambda(V)|]}
                       {E H_\Lambda(V)}\le C_g\sqrt{\pi/2}.
$$
这里 $\mathcal L_L$ 先对另一层取期望。绝对可和性及 $N$ 极限与格距稿相同。由此得 (1)，再以 $\sum(x_\beta+y_\beta)=2$ 得 (2)。

## 限制

(1) 控制的是每次**以这一层作树根**时的实验。不能不经证明就说它在任意更长树的隐藏记录里仍为相同的界。另一个缺口是有界变差并不排除在极短的 $t$ 区间内作出全部变化。它不能单独把公平根号的估计传到均匀插值号。
