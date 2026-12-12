# 实背景换成独立地抽取的定号硬钉

本页仍取精确临界最近邻零场三维无限自由态。用[有号实背景比较](../signed.md)、[远端磁荷传递](../../20261211-tangent-uniqueness/transport/charge.md)及[全尺度幂](../../20261211-tangent-uniqueness/rigidity/upper.md)。思路与 [t13v 有偏币](../../20261211-ising-kac-fold/coin.md)、[正场硬钉插值](../../20261211-c4-01-dilation-order/terminal/hard.md) 相近。这里**每枚钉的符号预先固定，随机的是是否钉**。允许全部符号混用，钉数为归一化乘子的量级，且可传复根、磁荷梯度以及分离外域整张记录的总变差。

## 有限选择表

在原格先给有限支撑实外场 $H$，令 $p_i=|\tanh H_i|$，$s_i=\operatorname{sgn}H_i$，删去 $p_i=0$ 的位置。取独立 Bernoulli 表 $P$，站 $i$ 入集 $A$ 的概率为 $p_i$。记 $E_A$ 为 $\sigma_i=s_i$ 对全部 $i\in A$ 的事件，$\mu_A$ 为零场给定 $E_A$ 的条件律，$\mu_H$ 为实场倾斜。另取
$$
         \widehat P(A)=P(A)\frac{2^{|A|}\Pr_0(E_A)}
                                      {E_0\prod_i(1+s_i p_i\sigma_i)} .
$$
则
$$
         \boxed{\qquad \mu_H=\sum_A\widehat P(A)\mu_A .\qquad}     \tag{1}
$$
逐因子用 $(1-p_i)+2p_i\mathbf1_{\{\sigma_i=s_i\}}=1+s_i p_i\sigma_i$。等价地，先抽 $\mu_H$，在符号匹配的站以概率 $2p_i/(1+p_i)$ 独立标记，未匹配的站不标。

以下 $G$ 为原格二点。设 $p_i\le1/2$，写
$$
       d_i=\sum_{j\ne i}G(i,j)p_j .
$$
有
$$
        \boxed{\quad D(\widehat P\Vert P)\le
           K\sum_i p_i\left[d_i^2+\sum_{j\ne i}p_jG(i,j)^2\right].\quad} \tag{2}
$$
按任意次序披露 $A$。给定过去，已入集站钉死，已未入集站撤去实场，未读站仍保留原实场。把当前 $i$ 的实场暂时去掉，记这时 $i$ 的均值为 $m_i$。实际条件入选率为 $p_i(1+s_i m_i)/(1+s_i p_i m_i)$。与 $p_i$ 的 Bernoulli 熵至多 $K p_i m_i^2$，由对数的线性上盖或卡方散度可得。若将过去各站的剂量按钉死为一、撤去为零计算，未来仍按 $p_j$ 计，得到的 $d_i$ 记为 $d'_i$。由绝对值场比较、GHS 及单站公式 $|m_i|\le d'_i$。各过去入选指示由条件入选率或 (1) 后的生成方式可耦合上盖到独立率 $2p_j$，故
$$
         E_{\widehat P}(d'_i)^2
              \le 4d_i^2+2\sum_{j\ne i}p_jG(i,j)^2.
$$
熵链式法则给 (2)。

## 同时读出实倾斜、复指数和远端量

取任意有限表的实线性磁窗 $Y=\sum_j f_j\sigma_j$，令 $c_i(f)=\sum_j G(i,j)|f_j|$，$q(A)$ 表 $E_A$ 的原格远端磁荷，$q(H)$ 表实场磁荷。则
$$
 \begin{aligned}
 E_{\widehat P}\big|\mu_A Y-\mu_H Y\big|^2
       &\le 8\sum_i p_i c_i(f)^2,\\
 E_{\widehat P}\big|\mu_A e^{iY}-\mu_H e^{iY}\big|^2
       &\le 8\sum_i p_i c_i(f)^2,\\
 E_{\widehat P}|q(A)-q(H)|^2&\le 8\sum_i p_i .                      \tag{3}
 \end{aligned}
$$
这里 $\mu V$ 表期望。依次披露 $A$，(1) 给条件均值鞅。两个披露结果所对应的律只差 $i$ 站钉成 $s_i$ 或释放，后者又是正负两种钉的混合。按共同背景 FKG 耦合正负两种钉，任一站的均值差至多 $2G(i,j)$，由实场差比较。因此 $Y$ 与 $e^{iY}$ 的条件均值改变幅度均至多 $2c_i(f)$。条件入选率至多 $2p_i$，鞅增量二阶矩相加得前两式。对第三式在一枚远站使用第一式，再除以零场相应远端二点并送远，有限表逐项即可。

若 $F$ 是任意外记录，且在任意共同实背景下，改变 $i$ 的正负钉对 $F$ 两份律的对数似然比振幅至多 $\delta_i\le1$，则
$$
 E_{\widehat P} D(\mu_A|_F\Vert\mu_H|_F)
                         \le K\sum_i p_i\delta_i^2.                \tag{4}
$$
左边是 (1) 联合律的互信息。按披露次序用链式法则。每一步两种结果的记录律密度比在 $[e^{-\delta_i},e^{\delta_i}]$，释放为混合仍有此界。以释放律代替无条件混合律只会增加平均熵，所以一步代价至多入选率乘 $K\delta_i^2$。对全部外层可先在有限子记录证，再取递增极限。

## 格宽与公共表

固定一路真实格宽分母 $r\to\infty$ 及相应切线 $X$，令 $u_r$ 为格胞密度乘子，$u_r\asymp g_r^{-1}$。取固定实光滑紧支 $h$，使用
$$
              H_i=u_r\int_{\text{胞 }i}h .
$$
此时 $\sum p_i\le K_h u_r$，$\max p_i\le K_h u_r/r^3$。由二点行和与泡上盖，
$$
       \max_i d_i\le K_h/u_r,\qquad
       \max_i\sum_{j\ne i} p_jG(i,j)^2\le K_h/u_r^3 .
$$
于是 (2) 给 $D(\widehat P\Vert P)\le K_h/u_r$。对任何固定实光滑紧支窗 $f$ 用同一格胞权形成 $Y$，则 $\max_i c_i(f)\le K_f/u_r$，故 (3) 在这些窗与磁荷除以 $u_r$ 后均为 $O(u_r^{-1})$。对与 $h$ 支撑相距正数的外域，任意全记录可用[实场赔率 (3)](../../20261211-tangent-uniqueness/box/posterior.md) 取 $\delta_i\le K/u_r$，故 (4) 亦为 $O(u_r^{-1})$。由 Pinsker 及 (2)，换回独立抽取表 $P$ 后，外记录总变差的期望为 $O(u_r^{-1/2})$。

还可把格点 $i$ 同时换成 $k i$，$k$ 任一固定正整数，磁单位仍用 $u_r$，场读数改为 $X_{kr}$ 的格胞密度乘 $u_r/u_{kr}$。$p_i$ 保持完全相同。换格后实场只作用于子格 $k\mathbb Z^3$，上面所有行和估计仍有同阶上盖。更一般地对任意固定 $\lambda>0$，用 $\lfloor\lambda i\rfloor$，当 $\lambda<1$ 会有碰撞，以下公共表只取 $\lambda\ge1$，两层互换足以处理反向。格点一一对应且距离在固定常数内可比。实场格窗等效于该层磁单位 $u_r$ 下的同一 $h$，即在极限场 $X(\lambda\,\cdot)$ 上施加 $h$。事实上两种离散测度的总变差有共同上界，单胞密度有共同上界，皆弱收敛到 $h\,dx$。分离二点核收敛和近对角可积控制给两种读数之差的二阶矩趋零，再用 Wick 传递指数。磁泛函传递用固定盒的一次范数上盖。

因此对每一固定有限组倍率和有限磁窗表，独立抽取的**同一** $A$ 以概率趋一同时满足下列逼近，收敛均指依概率。
$$
 \begin{aligned}
      \mu_{A,\lambda} e^{\sum_j z_j X_{r,\lambda}(f_j)}
         &\longrightarrow E_h^{X_\lambda}
                                  e^{\sum_j z_j X_\lambda(f_j)},\\
      q_\lambda(A)/u_r&\longrightarrow Q_{X_\lambda}(h),\\
      Dq_\lambda(A)[H_{r,\lambda}(f)]/u_r
                   &\longrightarrow DQ_{X_\lambda}(h)[f].        \tag{5}
 \end{aligned}
$$
$X_\lambda=X(\lambda\,\cdot)$，$X_{r,\lambda}$ 用 $\lambda r$ 的格胞宽及 $u_r$，$H_{r,\lambda}(f)$ 为相应格胞权，$Dq_\lambda(A)$ 在已钉状态上对额外场求导。第一式在复紧集上成立。说明如下。

第一式先由 (2)–(3) 对有理纯虚参数取可数稠密表。各边缘均值依概率有界，删去硬钉站、把钉的作用移到邻场后，实场协方差比较仍有同一上盖，故中心化指数矩有共同次高斯界。任意子列再取子列可使均值及有理纯虚表几乎处处同时收敛，正规族与解析唯一性给复紧集一致收敛。第三式可将磁荷在格上写为 $\ell(W_A e^{t X_{r,\lambda}(f)})/\mu_{A,\lambda}(e^{t X_{r,\lambda}(f)})$，$W_A=\mathbf1_{E_A}/\Pr(E_A)$。对分子固定一个物理距离充分大的非负远窗 $p_y$，按[远标式 (2)](../../20261211-tangent-uniqueness/transport/charge.md) 用零场二点作分母逼近 $\ell/u_r$。对实指数读数及其乘一个 $X_{r,\lambda}(f)$，余项为 $O(|y|^{-\gamma})$ 乘相应一次绝对矩。前者在零参数处为一，后者依概率有界。固定 $y$ 用第一式传递，再令 $|y|\to\infty$。第二式亦由 (3) 直接得到。

同一张表还有 $|A|/u_r\to\int |h|$，且任意 $0<\eta<1-2\beta/3$ 时，所有入选站的两两距离至少 $r^\eta$ 的概率趋一。前者用独立方差与格胞积分逼近，后者用过近格点对的期望 $O(u_r^2 r^{3\eta-3})$。按同样的子列法，可同时取任意预先指定的可数表的逐项极限。

## 对真实管半径的含义

给定 $Z_X(h+i t f)=0$，在同表钉定后的 $z\mapsto\mu_A e^{z X_r(f)}$ 上，(5) 和 Rouché 给趋向 $i t$ 的复根。根的实部允许再并入任意实背景。这给固定实倾斜下的根及磁荷梯度一份同时适用于不同倍率的稀疏硬钉实现。反向若允许任意确定的稀疏站集，(5) 的概率结论不足以保证它们仍对应所需的连续实倾斜。尤其这里没有对不同倍率的两份极限施加相等条件。
