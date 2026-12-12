# 宏观上可保留每一细分的三次余量

使用[软代理稿 (1)–(5)](macro.md)记号与候选输入，另用[任意虚部的实部下盖 (1)](../coefficient/minimum.md)。取任意 $0<p<1$。本页把代理稿的单项严格余量换成折扣后的全部尺度和。

## 格上预算

$H$ 在边长 $R$ 的盒内，$R$ 是正整数二幂。$\mu=\mu_h$，$Q=Q(h)=|\mu|$，$q(s)=G(0,se_1)$，$r_j=2^{-j}R$，$J=\log_2 R$。定义
$$
   E_j=q(r_j)\sum_{i\in H}\mu(i)\mu(B_{r_j}(i))^2,\qquad
                 F_R=\sum_{j=0}^J 2^{-p j} E_j.
$$
$E_0=q(R)Q^3$，$E_j\le C Q$，因为 $\mu(B)\le Q(h\mathbf1_B)\le C/g(r_j)$。本页的结论为，在[代理稿假设 (3)](macro.md)下，
$$
             a Q-Q(h')\ge c_{p,k,\gamma,C_*} F_R-o(1)/g(R)
                    \qquad(R\to\infty).                           \tag{1}
$$
关键是系数不随 $g(R)Q$ 的正下界改变。余项仍然只按宏观单位控制。

## 任意背景下的局部亏量

原格两份非负实场 $W,u$，$u$ 支在边长至多 $r$ 的立方内，$W$ 允许重叠。令 $D(s)=Q(W+s u)-Q(W)$。则
$$
                     D(1)-D'(1)\ge c q(r) D(1)^3.                 \tag{2}
$$
只需有限剂量。先在有限图用一远站磁化除以零场远端二点代替 $Q$。由 [实部下盖 (1)](../coefficient/minimum.md)，$\Re s>0$ 时 $\Re D(s)\ge0$，因为 $\Re m_{W+s u}\ge m_{W+(\Re s)u}\ge m_W$。自由耗尽及送远保持这一性质，固定支撑下也可由有限自旋表及 Lee–Yang 直接传到解析商。沿正实轴 $0\le D(s)\le Q(su)\le B=C/g(r)$，用 GHS。右半面正实部表示沿实轴为
$$
                  D(s)=\int_{[0,\infty)}
                             \frac{s}{s^2+x}\,d\nu(x).
$$
线性项由有界性排除，测度可有无限总质量。设 $d=D(1)>0$，取 $T=4B/d$。因 $x\ge T^2$ 时 $T/(T^2+x)\ge (T/2)/(1+x)$，该尾对 $D(1)$ 至多贡献 $d/2$。因此
$$
             D(1)-D'(1)=2\int(1+x)^{-2}\,d\nu(x)
                    \ge d/(1+T^2).
$$
这给 (2)。

对一份有限正场 $u=\sum u_l$，每块边长至多 $r$。写 $d_l=Q(u)-Q(u-u_l)$。由 GHS，$\sum d_l\le Q(u)$。按 (2)，
$$
   Q(u)-DQ(u)[u]\ge Q(u)-\sum d_l+c q(r)\sum d_l^3 .              \tag{3}
$$
故对 $b>1$，$b Q(u)-Q(bu)$ 不小于右边乘 $b-1$。在固定盒的单位下，对有限份不交的软代理块及正硬钉块也有此式。先在有限实强度下使用最后的不等式，再按磁荷极限取硬钉，不需定义无穷方向导数。

## 代理中的删除量

在[宏观稿](macro.md)中令参数 $\eta,\lambda$ 任意小。预先固定一个环号 $j$，用边长 $r_j$ 的大网格分块 $P_l$，只保留碰原表的块，数目至多 $C_j$。下文 $V=\sum V_l$ 是第一张代理表按各块分组的源，$V-V_l$ 表删组，避免无穷项相减。为控制删块时的误差，另定 $\delta>0$，将原场先改为下述 $\tilde h$。要证明
$$
           Q(V-V_l)\ge (1-C\lambda) Q(\tilde h\mathbf1_{P_l^c})
                                        -C_j\eta Q .                 \tag{4}
$$
先在固定大网格上分块，取平移使其面距 $4\delta r_j$ 内全部站的 $\mu$ 与像表分配之和至多 $C\delta Q$，$\delta$ 任意小。**将此带从两表预删**，两总荷改动至多 $C\delta Q$。将预删后的场记为 $\tilde h,\tilde h'$。对每一候选 $r\le\delta r_j$，每个有源小胞只碰一份保留大块。在原来的小网格随机平移中，额外对 $\tilde h\mathbf1_{P_l^c}$ 每份删带按其自身分配平均，共同选择使总损失至多 $C_j\eta Q$。按同一强胞升级与弱胞替换，略去大块 $P_l$ 时，第一表代理若用 $1+\lambda$ 代替 $1-\lambda$，就从上控制补集删带后的荷。确实[替换 (5)](replace.md)的第二式用于原表自身即可，或直接用其证明。将非负剂量共同减到原来的 $(1-\lambda)/(1+\lambda)$，磁荷由 GHS 凹性至少保留同样比例。这就证明 (4)。第一表升级代价也在 $\tilde h$ 上计。下文只用这份预删版本。

更直接地，为统一记号，令 $m_l=\mu_{\tilde h}(P_l)$，$d_l=Q(V)-Q(V-V_l)$。由 (4) 及第一表上盖，
$$
       d_l\le m_l+C_j(\eta+\lambda)Q,\qquad
       \sum_l m_l=Q(\tilde h).
$$
又 $|\mu_{\tilde h}-\mu|\le C\delta Q$，由[磁荷分配 (1)](packet.md)。

## 比较

由上述界，各 $d_l$ 的上盖及 $m_l$ 的上盖均为 $C/g(r_j)$。对 $j$ 固定，$g(r_j)/g(R)$ 沿子列收敛到正数。用 $(m_l^3-d_l^3)_+\le C(m_l-d_l)_+/q(r_j)$ 和负部的单边误差，得
$$
  q(r_j)\sum_l m_l^3\le q(r_j)\sum_l d_l^3+
             C\left[Q-Q(V)+Q(V)-\sum_l d_l\right]
                     +C_j(\eta+\lambda)Q .
$$
$E_j$ 由 $C q(r_j)\sum m_l^3+C_j\delta Q$ 上盖，因为任一半径 $r_j$ 的球只碰固定个相邻块，在邻块质量上用 $a b^2\le(a^3+2b^3)/3$。

在[宏观稿](macro.md)的传递中，把 (2) 所用的实轴严格余量换成 (3) 后的多块式。具体地，取 $l_0=a(1+\lambda)/(1-\lambda)$。第一表代理乘 $l_0$ 后的磁荷，乘 $A_k$ 并将内部剂量除以 $A_k$，按该稿的连续次序上盖第二表。因此
$$
  a Q-Q(h')\ \ge\ a (Q-Q(V))
       +\gamma\big[Q(V)-\sum_l d_l+c q(r_j)\sum_l d_l^3\big]
       - C_j(\delta+\eta+\lambda)Q-o_{R\to\infty}(1)/g(R)
$$
按共同宏观单位理解，亦即对固定参数乘 $g(R)$ 后取下极限。这里 $Q-Q(V)\ge-C_j\eta Q$。结合前一式，先送 $R$，再令 $\delta,\eta,\lambda$ 趋零，得到 $aQ-Q(h')\ge c_1 E_j-o(1)/g(R)$，$c_1>0$ 独立于固定 $j$。若 $Q(V)-\sum d_l$ 的系数 $\gamma$ 很大，可将其降到 $\min(1,\gamma)$。按 $2^{-p j}$ 加权求和，先固定层数再以 $E_j\le C Q$ 去尾，证明 (1)。
