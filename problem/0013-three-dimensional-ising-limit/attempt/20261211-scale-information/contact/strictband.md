# 两场新方向在首端有严格隙，能通过退步检验的后续排名同样有严格隙

Lacia，ising-max-04（t180）。与 09 合攻的候选。接本批[分布方向 (1)–(3)](isolate.md)、[指定门槛 (1)–(4)](bandgap.md)、09 [再分配 (1)–(6)](../../20261211-ising-c4-09/projection/spread.md)、[有限排名 (1)](../../20261211-ising-c4-09/projection/tight.md)（d00a7dd5）、[截顶剂量 (1)–(3)](../../20261211-ising-c4-09/projection/axis.md)（33b250bf）、[同窗上盖 (4)](../../20261211-ising-c4-09/projection/common.md)（35993015）和 01 [截顶 (3)–(5)](../../20261211-c4-01-dilation-order/covariance/cap.md)（4bd22e4e）。在后续排名处要比较从两侧靠近的磁极点，不能只读两场的根前余量。

## 量词

用再分配稿有量分支的真格表及该批所选 $K,b_U,v_U$。大侧 $f_W=w$，小侧 $f_Z=w/\rho$，内表 $v_U=f_U|_P$。原有源方向 $a_U\le t v_U$ 有 $D_{a_U}J_U(v_U)\asymp1$ 且逐点势有上盖。采用 09 截顶剂量的时刻和极小族，
$$
        0<t=o(T),\qquad M(1)=1,\qquad m=M(e^T),\qquad
             -\log\rho=o(t^3),\quad\sigma=\log(m/\rho)=o(t).
$$
$J_U(v_U)\asymp1$，$J_Z(v_Z)-J_Z(e^{-\sigma}v_Z)=o(1)$，反向宏观首根上确界 $B_0>1$。取固定 $B,m_0>0$ 及同一可测方向
$$
       0\le c_W=c\le B b_W,\qquad c_Z=c/\rho,\qquad
                                  D_cJ_W(v_W)\ge m_0 .
$$
小侧同一读数也有正下盖，由中央区域 $h_i(v_U)$ 对两场可比。用下列同一仿射参数 $s$ 读配分正倒根：
$$
 \begin{array}{c|c}
          v_W+s c & \lambda_{j,W}\\
          v_Z+s c_Z & \lambda_{j,Z}\\
         (v_W+s c)/m &\bar\lambda_{j,Z}\\
         e^{-T}(v_W+s c)&\widetilde\lambda_{j,W}.
 \end{array}
$$
空处补零。令 $r_T=\widetilde\lambda_{1,W}$。有常数 $d_0>0$ 对全部这些方向一致使
$$
  \boxed{\qquad
          \lambda_{1,W}\ge d_0+\max(\lambda_{1,Z},r_T).
            \qquad}                                                 \tag{1}
$$

若两场的 $h_i(v_U)\,db_U$ 的宏观极限无原子，则对任意固定 $\epsilon>0$，存在 $d_\epsilon>0$ 对充分晚的行有
$$
   \boxed{\qquad
     \lambda_{j,W}\ge r_T+\epsilon
                \quad\Longrightarrow\quad
     \lambda_{j,Z}\le\lambda_{j,W}-d_\epsilon .
          \qquad}                                                  \tag{2}
$$
若有原子，对沿列指定的方向仍可用 (2)，将左侧的 $r_T$ 换成 $\max(r_T,l_{*,Z},l_{*,W})$，$l_{*,U}$ 如分布方向 (2)，常数可读所用列。此处 $\lambda_{j,Z}$ 是原格对齐，未再乘 $e^{-\sigma}$。计数上盖已使符合条件的排名处于固定有限段。

## 两处剂量的传递

首先对任意固定 $\epsilon>0$，若 $\lambda_{j,Z}\ge l_{*,Z}+\epsilon$，则
$$
                         \bar\lambda_{j,Z}=\lambda_{j,Z}+o(1).
                                                                    \tag{3}
$$
同样 $j=1$ 时无额外条件。在无原子情形诸误差对所有允许的 $c$ 一致。事实上再分配 (1) 给 $b_Z$ 的两份逐点势一致有界。与[公共高度的换剂量证明](edgegap.md#新方向单独逼近边界)（d5ec02f6）相同，在原底表及其一切下表上先加 $s c_Z$，小固定正 $s$ 时各点 $h_i$ 最多变固定倍，再沿删量积分，得
$$
       J_Z(v_Z+s c_Z)-J_Z(e^{-\sigma}(v_Z+s c_Z))=o(1).
$$
方向同乘剂量的误差只付 $O(\sigma)$，用共同小段的方向导数上盖。这一步不要求 $c\lesssim T v_W$。两份方向磁谱支在共同有界区间，故有相同弱极限。各枚原倒根在缩小剂量时只能向下走，按[谱移 (3)](../../20261211-ising-c4-09/projection/interlace.md)（1d694a9b）的 Schur 补。所计及排在前面的各枚原倒根都有统一正间距和正磁权下盖，缩后不能少掉任何一枚。逐枚用单调和计数即得 (3)。首枚用分布方向 (1) 即够。

其次对每行和所有 $s>0$ 满足 $1/s>r_T$，大侧
$F_W(v_W+s c)<e^T$。故
$$
     \#\{i:\bar\lambda_{i,Z}>1/s\}
                         \le\#\{i:\lambda_{i,W}>1/s\}.
                                                                    \tag{4}
$$
这是 09 截顶剂量 (3) 证明末段的同一论证，使用的是当前 $F_W$ 判据。只在径向角表的截顶范围内运用宏观排名序，未假设新方向逐格受 $t v_W$ 支配。

## 第一枚

有 $J_W(v_W)-J_W(v_W-a_W)\gtrsim1$，按原有源方向逐点势沿退步积分。对所有 $s<1/\lambda_{1,W}$，置 $u=v_W+s c$。因 $u-e^{-T}u\ge a_W$，由[单调权](budget.md)的超模性，正如公共高度 (2)，
$$
          J_W(e^{-T}u)\le C,\qquad J_Z(u/m)\le C .                 \tag{5}
$$
后者用同窗上盖 (4)。内表单位不变。

退步后的顶不能趋近原顶。若一列 $r_T-\lambda_{1,W}\to0$，需要保证退后顶有磁权，不能直接用原表的谱。为此在 $\widetilde v=e^{-T}v_W$、$\widetilde c=e^{-T}c$ 上用 09 [精确长度 (1)](../../20261211-ising-c4-09/projection/essential.md)（7647bac4）。底表减小，固定门槛以上计数仍一致有限；可加长度有下盖。一切 $\widetilde c'\le\widetilde c$ 上 $\widetilde m'=D_{\widetilde c'}J_W(\widetilde v)\to0$ 都使对应的顶趋零。确实再分配 (6) 的证明只需小尺度势尾和标质量，前者由[局部增量 (1)](load.md)（f2c24132）及局部权包含，在底表减小时仍一致小；其余尺度行和至多 $C_r\widetilde m'$，再用[算子 (1)](operator.md)（899dec65）及 $F(\widetilde c)\to0$。所以若退后顶有正下盖，其极限也是方向磁谱的正原子，和 09 有限排名稿末段一样。这与 (5) 在原顶前的一致上盖矛盾，先固定 $s$ 再逼近共同极点。对小侧顶用 (3) 和原顶正磁权，同样由 (5) 排除大于或逼近大侧顶，证得 (1)。

## 后续各枚

若 (2) 失败，沿反例列令 $j$ 固定，$\lambda_{j,W}\to l\ge\epsilon$。由 (3)–(4) 余下唯一可能为
$$
                   \bar\lambda_{j,Z},\,\lambda_{j,Z}\to l .
$$
两边在所计排名有固定邻隙。小侧截顶后的上一根若有仍与之分离，由 (3)；下一枚用缩小剂量单调和原隙。两场方向磁谱取共同极限，$j$ 处有正质量 $p_Z,p_W$。对小固定 $\delta>0$ 取 $s_\pm=1/l\pm\delta$，充分小时 $1/s_\pm>r_T+\epsilon/2$。两场在 $s_-$ 处穿过的根数都是 $j-1$，在 $s_+$ 处都是 $j$，这里小侧按截顶后的表。两点都满足
$$
                J_W(e^{-T}(v_W+s_\pm c))\le C_\epsilon .
$$
用方向谱量的上盖，分母由退后顶隔开。其它方向磁极点也与该两值有隙，故先送行号，在两种剂量处分别有
$$
 \begin{aligned}
       J_W(v_W+s_\pm c)&=\mp p_W/(l^2\delta)+O(1),\\
       J_Z((v_W+s_\pm c)/m)&=\mp p_Z/(l^2\delta)+O(1).
 \end{aligned}
$$
右边表示取极限后的值，负方向谱仍可保留。对充分小的固定 $\delta$，大侧绝对值超过退后上盖。用 01 截顶 (3) 仅取宏观第一排名。根前一侧大侧为正，按原首根最优比一得 $J_Z((v_W+s_-c)/m)\le J_W(v_W+s_-c)$；根后一侧大侧为负，得 $J_Z((v_W+s_+c)/m)\le B_0 J_W(v_W+s_+c)$。宏观小侧与小窗同除 $m$，因 $J_{Z/m}(u)=mJ_Z(u/m)$ 两个因子抵消。令 $\delta\downarrow0$ 得 $p_Z\le p_W$ 及 $p_Z\ge B_0 p_W$，矛盾。

因此凡 $D_cJ_W(e^{-T}v_W)\to0$，就有 $r_T\to0$，无原子时每个固定正门槛均可用 (2)。没有证明 $r_T$ 总趋零，特别未从退步前后各有一份共同位置测度推出该极限。
