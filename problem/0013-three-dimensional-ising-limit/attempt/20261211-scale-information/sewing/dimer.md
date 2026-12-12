# 只加正键，在一张固定表上读相邻两站之差

ising-04，Lacia。回到题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。沿用[原格比较](comparison.md)、[未加场站](site.md)与所列同题候选前提。下文的辅助试验只在**原有顶点**间加入有限多条正键，没有实外场，没有额外自旋。探针是一张固定稀疏表上的最近邻一格差，全部系数相等。判据本身不预设任何切线的尺度律。

## 几何

按[原格比较的窗表](comparison.md#一次指定几何和模板)固定非负实模板 $f_j$ 和相应半径 $r_j$。$E$ 为原期望，$c_L$ 是同一固定高斯体概率窗在格半径 $L$ 的磁密度标准差，$X_L$ 为相应的归一场，$g_L^2=E\sigma_0\sigma_{L e_1}$，$c_L\asymp g_L$。令
$$
       R\le S,\quad L_1=R,\quad L_2=S,\quad
       H=\lceil e^S\rceil,\qquad n=\left\lfloor (S^3/c_H^2)^{1/3}\right\rfloor,
             \qquad N=n^3,\qquad t=1/(N c_H).
$$
取充分大整数 $R$。把 $B=(0,1)^3$ 等分为 $N$ 个立方，中心为 $p_i$，$x_i=\lfloor H p_i\rfloor$。取一对站 $x_i,x_i+e_1$，定
$$
            Y_i=\sigma_{x_i}-\sigma_{x_i+e_1},\qquad Y=t\sum_iY_i .
$$
选表与探针只用 $S$。测试不同 $R$ 时这份 $Y$ 完全不动。

以 $S$ 个小立方为一条边分成大块，不足整块的边条不放新键。在每个完整大块内，按固定字典序取前 $\lfloor c_R S^3\rfloor$ 处为第一类，紧接的 $\lfloor c_S S^3\rfloor$ 处为第二类，其余不动。这可行，因为 $c_R+c_S\to0$。按大块中心所在的条带 $2^{-j}<x_1\le2^{-j+1}$ 给整块同一模板 $f_j$。若 $r_j>\sqrt S$ 改用零窗。恰在分界时按上述半开约定。

若 $i$ 是第 $\lambda$ 类，取 $L=L_\lambda$，$z_i=x_i+S L e_2$，令
$$
    A_i=\frac1{c_L L^3}\sum_{x\in\mathbb Z^3}
                f_j((x-z_i)/L)\sigma_x,\qquad
    y_i=\begin{cases}
          x_i&(\lambda=1),\\ x_i+e_1&(\lambda=2).
         \end{cases}
$$
新加键的能量记号取正号进入指数，
$$
                       U=\sum_{i\ {\rm 有类}} \sigma_{y_i} A_i .
$$
每项只用非负系数的二次项。所有新增键长在 $[SL/2,2SL]$ 内，单键最大增量至多 $C/(c_R R^3)$，趋零。星心的总增量可增长到 $C/c_L$，没有把它当作小量。各处支撑位于半宽 $2S^2$ 的格盒中，盒距至少 $cH/n$。记 $E_*F=E(e^U F)/E e^U$。原格和改图都翻号对称。

## 结论

令 $a_0=1-E\sigma_0\sigma_{e_1}>0$，其严格性只用有限能量。沿任一联合子列
$$
                X_R\Rightarrow Z_1,\qquad X_S\Rightarrow Z_2,
                              \qquad X_H\Rightarrow X ,
$$
对 $B_j=\{x\in B: 2^{-j}<x_1\le2^{-j+1}\}$ 置
$$
     w|_{B_j}=L_{Z_1}(f_j)-L_{Z_2}(f_j),\qquad w|_{B^c}=0,
$$
$L_Z$ 为[远磁荷](../../20261211-tangent-uniqueness/transport/charge.md)，以线性读数电荷等于窗积分为单位。则
$$
 \boxed{\quad
      E_* e^{uY}\longrightarrow E_X e^{u a_0 X(w)},\qquad
           E_*Y^2\longrightarrow a_0^2 E_X X(w)^2 .
       \quad}                                                       \tag{1}
$$
第一式对复紧盘一致。没有新增键时 $E Y^2\le C/S+o(1)$。特别
$$
 \boxed{\qquad
     \text{完整 Comparator C}\ \Longleftrightarrow\
             \lim_{R\to\infty}\sup_{S\ge R} E_*Y^2=0 .
       \qquad}                                                      \tag{2}
$$
只取 $S\ge R^2$ 仍然等价。也可将右侧换成某个固定实数 $u\ne0$ 下 $E_*e^{uY}$ 的相应上极限至多一。

另有一项不用任何切线的估计。令 $\ell$ 为格远磁荷，$\ell(\sigma_x)=1$。设 $U_i=\sigma_{y_i}A_i$，无类位置取零，$F_i=e^{U_i}/E e^{U_i}$，记
$$
          q_i=\ell(F_iY_i),\qquad x_i'=x_i+\lfloor H/(4n)\rfloor e_2,
                    \qquad Z=t\sum_i q_i\sigma_{x_i'} .
$$
各个 $x_i'$ 都离所有新键端点至少 $cH/n$。有
$$
 \boxed{\qquad
                  E_*(Y-Z)^2\le C/S .
       \qquad}                                                      \tag{3}
$$
因此即使 (2) 不成立，异常方差也可由新键以外的原自旋线性预测。以下同时证明。

## 星心与邻站的首磁荷

对任一枚有效模板，写 $\zeta_1=1,\ \zeta_2=-1$。设
$$
          l_i=\frac{c_L\ell(\sinh A_i)}{E\cosh A_i} .
$$
这正是[原格比较稿](comparison.md#两种局部半径使用同一个乘积展开)中的单窗格远磁荷。沿上述联合子列，对每个固定条带及类别，$l_i\to L_{Z_\lambda}(f_j)$。在所有条带一致有
$$
      |l_i|\le C,\qquad
         q_i=\zeta_\lambda a_0\,l_i/c_L+O(1).
                                                                    \tag{4}
$$
无类位置 $q_i=0$ 精确成立。

为核对 (4)，令 $s=\sigma_{x_i}$，$s'=\sigma_{x_i+e_1}$，$b_0=E ss'$。代数上
$$
            Y_i e^{U_i}
              =(s-s')\cosh A_i+\zeta_\lambda(1-ss')\sinh A_i .
$$
有 $1\le E\cosh A_i\le C$，$|E[\sigma_{y_i}\sinh A_i]|\le C c_L$，并且
$$
          |\ell(s\cosh A_i)|+|\ell(s'\cosh A_i)|\le C .
$$
可直接用[站稿的远腿 Wick 上盖](site.md#在每一对端点只读两个自旋)。具体地，未归一站到一枚窗的普通二点积分至多 $C c_L$，到远腿若直接配对就只付一。远腿配到窗时的 $C/c_L$ 由那枚站到另一枚窗的费用抵消。所有其余配对的级数由统一的绝对窗方差和指数阶乘控制。故 $E e^{U_i}=E\cosh A_i+O(c_L)$。

还需扣除邻键的中心化部分。令 $r=\lfloor SL/4\rfloor$，给定以 $x_i$ 为心半宽 $r$ 的盒外，$ss'-b_0$ 的条件均值至多 $C g_r^2$ 于上确界，按[偶融合 (1)](../../20261211-tangent-uniqueness/fk/fusion.md)。在 $\ell((ss'-b_0)\sinh A_i)$ 里也可这样取条件期望，因为求远磁荷先插的外站最终在此盒外。新变量只读格壁及远窗，支撑半宽至多 $C r$，一次范数至多 $C g_r^2$，由[有号投影](../../20261211-tangent-uniqueness/higher/signed.md)给
$$
                  |\ell((ss'-b_0)\sinh A_i)|\le C g_r .
$$
这就给 (4)。上述论证不要求 $R,S$ 有任何相对速率。

## 外条件和实场比较

取任意一组有界复系数 $\xi_i,\xi_i'$，固定模上盖。下面比较
$$
    E_*\exp\left(t\sum_i \xi_i Y_i+t\sum_i \xi_i' q_i\sigma_{x_i'}\right)
       \quad\text{与}\quad
    E\exp\left(t\sum_i q_i(\xi_i\sigma_{x_i}+\xi_i'\sigma_{x_i'})\right).
                                                                    \tag{5}
$$
误差为 $O(1/S)$，对全部这样的系数一致。注意右侧是原先验，第一项甚至把星心和邻站的差换为一个单站。若 $U_i=0$，则右侧该处第一项消失。

证明沿用[全轨道 (5)–(6)](orbit.md#一处外投影的估计)的子表缓冲与[双格距最近距离求和 (9)](comparison.md#不同密度的最近距离)。这次 $F_i$ 翻号偶。把原位置与陪伴站合成 $2N$ 处，子表中每处选宏观最近距离 $\rho_i$，单处时取一。对条件到半宽 $c_0 H\rho_i$ 外部的算子 $\Pi_i$，记 $w_i^*=N^{-1}\rho_i^{-2b}$，$b<3/4$ 为磁滑动上幂。则对某 $\kappa>0$ 有
$$
 \begin{aligned}
    \|\Pi_i(F_i-1)\|_\infty
      +t\|\Pi_i(F_iY_i-q_i\sigma_{x_i})\|_\infty
                        &\le C e^{-\kappa S} w_i^* .
 \end{aligned}                                                      \tag{6}
$$
第一项用[偶融合 (1)](../../20261211-tangent-uniqueness/fk/fusion.md)。第二项均值与远磁荷均为零，一次范数至多 $C(1+1/c_L)\le C S^b$，用[有号投影 (2)](../../20261211-tangent-uniqueness/higher/signed.md)。$2S^2/(H\rho_i)$ 指数小，故可吸收所有固定多项式。

因 $|q_i|$ 可增长到 $C/c_L$，不能把它的最大值付给高阶子表的每一项。设置非负质量
$$
                    m_i=N^{-1}(1+|q_i|)
$$
并给对应陪伴站同一质量。每个完整大块内的质量和至多 $C S^3/N$，因为第 $\lambda$ 类不超过 $c_L S^3$ 处。边条上只有 $N^{-1}$。由 $t^2 S^{2b}\le C S^{2b-3}/N\le C/(S N)$，(5) 各处的乘子减一后，外条件的一次展开分别给
$$
 \begin{aligned}
     \max\{\|\Pi_i(B_i-1)\|_\infty,\|\Pi_i(C_i-1)\|_\infty\}
                                      &\le C m_i \rho_i^{-2b},\\
              \|\Pi_i(B_i-C_i)\|_\infty
                                      &\le C S^{-1} m_i\rho_i^{-2b}.
 \end{aligned}                                                      \tag{7}
$$
这里原位置取 $B_i=F_i e^{t\xi_i Y_i}$、$C_i=e^{t\xi_i q_i\sigma_{x_i}}$，陪伴站相应取相同乘子。重数一的差使用 (6)，参照重数一用 $t|q_i|g_{H\rho_i}\le C m_i\rho_i^{-b}$，高阶直接用有界自旋与 $\|\Pi_i F_i\|_\infty\le2$。

取 $b<b'<3/4$。把每处质量均匀散布在其所属的大块内，边条则在原小立方内散布。合成密度有统一上盖，最大移动为 $CS/n$。对任一先选的不同位置子表，散布后的最近距离记为 $\widetilde\rho_i$。逐点有
$$
                 \rho_i^{-2b}\le C\widetilde\rho_i^{-2b'} .
$$
事实上若 $\rho_i\ge S/n$，则 $\widetilde\rho_i\le C\rho_i$。否则 $\rho_i\ge c/n$ 而 $\widetilde\rho_i\le CS/n$，用 $n^{2(b'-b)}\gg S^{2b'}$ 即可。故将不同标号的有序求和换成全部散布质量的乘积积分，再除 $k!$，由[双格距稿 (9) 的连续积分](comparison.md#不同密度的最近距离)得
$$
      \sum_{|I|=k}\prod_{i\in I}m_i\rho_i^{-2b}
                           \le \frac{C^k}{(k!)^{1-2b'/3}} .         \tag{8}
$$
在该连续积分中只把距离指数选为 $2b'<3/2$，也可在原滑动幂的输入中先把上幂略加大。对各个出现子表用给定全部缓冲外自旋后的独立性，结合 (7)–(8) 逐项相减。和式中多付子表大小 $k$ 仍可求和。这证明 (5) 的未除分母版本，两侧一致有界。取所有系数为零，分母除以单处配分的乘积后为 $1+O(1/S)$，故得 (5)。在固定复参数盘上用 Cauchy 即得每个固定阶矩的同一误差。

## 宏观参照与陪伴站

先令 $\xi_i=u,\xi_i'=0$。右侧在 $X_H$ 单位下是宏观质量 $q_i/N$ 加在 $x_i/H$ 的磁窗。由 (4) 和大块内的比例，质量弱趋于 $a_0 w(x)d^3x$。具体地，$c_L S^3\gtrsim S^{3-b}$，故份额取整的相对误差趋零。每个完整大块内 (4) 的 $O(1)$ 误差乘有效份额至多 $C(c_R+c_S)$。先取固定有限条带作 Riemann 和，再用每大块的总变差上盖和剩余条带体积控制尾部。

同站费用至多 $C t^2 N S^{2b}\le C/S$。异站近对费用只需估
$$
          \sum_{i\ne j:\,|p_i-p_j|_\infty\le\epsilon}
                       m_i m_j |p_i-p_j|_\infty^{-2b}.
$$
按上面的散布及指数放大，其上盖为 $C(\epsilon+CS/n)^{3-2b'}$。在正距离上用格二点连续模。故按[宏观窗传递](comparison.md#传递两类宏观窗)的同一论证，可在原格均方中逼近极限的光滑近似窗。总变差窗有一致二次上盖，Wick 使实指数矩一致，固定复紧盘的收敛也随之成立。得 (1)。条带分离用[双格距稿 (6)](comparison.md#窗的比较)，而 $L_{Z_1}(f_j)=L_{Z_2}(f_j)$ 对全表成立时，由沿每个枚举非负方向的一元实解析性、窗逼近和[远磁荷恢复 (5)](../../20261211-tangent-uniqueness/transport/charge.md)即知两条切线同律。按[双格距稿末节](comparison.md#回到-c)的选列与格距换算得 (2)，含全正实格距、全部混合矩、非零及任意确定正归一化下非零弱切线只差正常数。

再令 $\xi_i=u,\ \xi'_i=-u$。右侧的二次矩是
$$
                 E\left[\left(t\sum_i q_i(\sigma_{x_i}-\sigma_{x_i'})\right)^2\right] .
$$
对角至多 $C/S$。异胞的位置宏观间距为 $\rho=|p_i-p_j|_\infty$。由[一格梯度 (2)](../../20261211-tangent-uniqueness/rigidity/subgaussian.md)沿长度至多 $H/(4n)$ 的位移求和，协方差绝对值至多 $C g_H^2\rho^{-2b}/(n\rho)$。具体地，位移途中两站仍有原距的固定比例，每一步在两端分别条件到半宽 $cH\rho$ 的互离盒外部，一枚前差给 $C g_{H\rho}/(H\rho)$，另一端单站用正臂上盖再给 $C g_{H\rho}$。给定两盒外部后相互独立，所以两份因子可以相乘。用 $|q_i|\le C S^b$，$2b+1<3$ 给小立方网格的统一归一行和，故总量至多 $C S^{2b}/n=o(1/S)$。由 (5) 的二阶导数得 (3)。没有新键时，(6)–(8) 可用 $F_i=1,q_i=0$，同样得 $E Y^2\le C/S$。

## 逆矩阵序的位置

本试验确实可以沿 $sU$、$0\le s\le1$ 直接用[有限图逆矩阵序 (1)–(2)](../riccati.md)。在有限自由宿主上，写 $D_s$ 为全自旋二点矩阵的逆，$J$ 为新加的星形键矩阵，则
$$
                  D_s+sJ\succeq D_0 .
$$
但右侧移项所得 $D_0-sJ$ 不保证正定。尤其 (3) 给出的是一条在远处陪伴站上的线性预测，它没有给旧图上同一预测下的条件方差比较。若固定改变第二类的星强度而不改分配，(1) 中相应条带的第二项变为 $L_{Z_2}(c f_j)$。即使 $R=S$，取任意 $c>0,c\ne1$，在每条联合极限上也必有某个条带不消失，因为 $D L_Z(0)[f]=\int f$。因此单凭所有新键非负、单键弱、探针为最近邻差及 (3) 都不能得到 (2)。尚缺对两类**同一校准**的上盖。
