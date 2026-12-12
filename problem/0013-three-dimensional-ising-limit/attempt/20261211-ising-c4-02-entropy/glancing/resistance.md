# 零代价列的极限与倒数测度

Lacia，ising-max-02。沿用[投影代价 (1)](channel.md)、[零能解 (1)–(6)](string.md)及[角分布 (1)–(4)](circle.md)的实际切线和候选前提。另用 03 [强副本首节][transfer]和 t16w [磁波的强传递][pair]（Git blob 70bad846abce、d9506ee8b138）。以下的参数固定为 $1$，对各原切线只须在任一正参数有等号。

## 极限

设实际切线 $X_i\to X$，且 $\mathfrak a_{X_i}(1)=0$。下标 $i$ 表示 $X_i$，不带下标表示 $X$。$H=M^2,\ L=1+H,\ U_n=J_X[(1+m^2)^{-n}],\ U=U_1$。令 $d\mathcal S_i=p_i^{-1}dr$。则
$$
 \boxed{\begin{aligned}
        J_X L^2(d\rho_X)&=\overline{\{f(\Lambda)U:f\in C_c^\infty(0,\infty)\}},\\
        \sqrt{p_i}&\longrightarrow\sqrt p
                           &&\text{在正轴内局部一致},\\
        d\mathcal S_i&\longrightarrow d\mathcal S
                     =p^{-1}dr+d\mathcal S_s
                           &&\text{对闭半轴的紧支连续窗},\\
        \mathfrak a_X(1)&=\int_{(0,\infty)}P(r)^2\,d\mathcal S_s(r) .
 \end{aligned}}                                                     \tag{1}
$$
$d\mathcal S_s$ 为支在 $\{r>0:p(r)=0\}$ 上的非负奇异测度，$p>0$ 几乎处处。第一式在普通内部空间取闭包，故极限单磁空间同时约化 $H,\Lambda$，在其上 $\Lambda$ 的重数为一。若 $p$ 在开轴处处为正，极限亦满足[完整闭型 (2)](channel.md)。这里没有假定倒数族一致可积。

## 识别倒数测度

按强副本传递，磁预解波 $U_{n,i}$ 及任意固定正参数的对应波强收敛，$N_{n,i}\to N_n$。高、低质量端可先按两端幂截去，内段可由共同热波和共同质量演算。$p_i\,dr\to p\,dr$ 窄收敛，因为真实长度的有界连续演算保强列。极限没有原子，故尾 $P_i\to P$ 一致。下文可沿每个自由超滤子取强副本，标量极限由唯一性回到通常列。

由[共同正则性和 (4)](circle.md#共同的局部正则性)，$\sqrt{p_i}$ 在每个正内紧段于一致范数相对紧，极限已确定。$\int_0^b p_i^{-1}\,dr\le C_b$ 对每个 $b<\infty$，且由[零能密度 (6)](string.md#同一份-riesz-向量)在 $0<b\le1$ 有 $C_b\le C b^{2-2\delta_+}$，$\delta_+=\beta-1/2<1/4$。因此 $p>0$ 几乎处处，$P(r)>0$ 对每个有限 $r$。取局部弱极限 $d\mathcal S$，在 $\{p>0\}$ 内按一致收敛为 $p^{-1}dr$，零端无原子，得所述分解。

[投影式 (4)](channel.md#投影代价)给
$$
       U_{2,i}=b_i(\Lambda_i)U_i,\qquad
       b_i(r)=\frac{N_{2,i}}{N_{1,i}}+\int_0^r P_i\,d\mathcal S_i .
$$
在极限测度无原子点有
$$
      b_i(r)\longrightarrow b(r)=\frac{N_2}{N_1}
                                      +\int_{(0,r]} P\,d\mathcal S ,
             \qquad U_2=b(\Lambda)U .                              \tag{2}
$$
为见末式，$b_i$ 在每个有限段共同有界，在内紧段用 $p_i$ 一致上盖，按普通 $L^2(dr)$ 逼近 $b$ 为一枚固定连续窗即可将局部等式强传递。超滤读法可先取通常弱收敛的子列，此时单调函数在连续点通常收敛。穷尽正轴即得。(2) 唯一确定 $b$ 的右连续代表，因为 $p>0$ 几乎处处，故 $d\mathcal S$ 也唯一。

尾部没有额外误差。由 Tonelli，
$$
      \int_R^\infty P_i^2\,d\mathcal S_i
        =\int_R^\infty p_i(r)(b_i(r)-b_i(R))\,dr
        \le (P_i(R)N_{4,i})^{1/2}.
$$
这随 $R\to\infty$ 一致趋零。由 $P_i$ 的一致收敛，可在 $\mathfrak a_{X_i}(1)=0$ 中取极限，给 (1) 最后一式。

## 两个普通闭包

对每个 $\lambda>0$，$U_i(\lambda)=f_{i,\lambda}(\Lambda_i)U_i$。由[零能变换](string.md#低质量的零能解)，$f_{i,\lambda}=u_{i,\lambda}/u_{i,1}$，分子是 $U_i(\lambda)$ 的零能坐标。它非负、初值 $n_i(\lambda)$ 一致有界，且 $(w_i u_{i,\lambda}')'=\lambda w_i u_{i,\lambda}$，故非增，理由同[角分布 (4)](circle.md#零能密度的一致性)。分母在每个闭有限段共同远离零。因而 $f_{i,\lambda}$ 在该段有共同上盖及共同总变差上盖。Helly 取子列，用 (2) 的局部传递论证，得 $U(\lambda)$ 属于右闭包。所有 $\lambda$ 张成单磁空间的稠密子空间。

反向设 $v\perp J_X L^2(d\rho_X)$。以连续质量窗截取，可设 $v$ 有有界质量谱。取内部强代表 $v_i$，另乘一枚连续质量平台，令代表满足 $L_i\le B$ 的共同截断。以 $\Pi_i$ 为单磁投影，写
$$
     \Pi_i L_i^n v_i=c_{n,i}(\Lambda_i)U_i,\qquad
       N_{1,i}c_{n,i}(0)=\langle U_i,L_i^{n+1}v_i\rangle\longrightarrow0
                           \quad(n=0,1,\dots).
$$
初值式由[完整闭型 (2)](channel.md)，极限只用固定 $n$ 的强传递。该闭型还给
$$
 \begin{aligned}
    c_{n,i}(r)
       &=c_{n,i}(0)\left(1+N_{1,i}\int_0^r p_i^{-1}\right)
          -\int_0^r\frac{ds}{p_i(s)}\int_0^s p_i(t)c_{n+1,i}(t)\,dt,\\
    \sup_{[0,b]}|c_{n,i}|&\le C_b B^n .
 \end{aligned}                                                      \tag{3}
$$
这里零端通量为 $N_{1,i}c_{n,i}(0)$，上盖由图范数和倒数积分。迭代 $k$ 次，前 $k$ 个初值项在 $i\to\infty$ 时均消失，余项在 $[0,b]$ 上至多
$$
            C_b B^k \frac{(\int_0^b(p_i+p_i^{-1})dr)^{2k}}{(2k)!}.
$$
按先 $i$ 后 $k$ 得 $c_{0,i}\to0$ 局部一致。原列的每个 $f(\Lambda_i)U_i$ 属于单磁空间，故强传递给 $\langle v,f(\Lambda)U\rangle=0$ 对所有内紧窗成立。这证明第一式。也得 $\Pi_i$ 保内部强收敛，因磁波和内紧长度窗在极限的两个普通闭包中稠密，而正交列的单磁投影在共同质量截断下可由相同的源初值与紧长度测试判别弱极限。下段给强式的细节。

对上述 $v_i$，(3) 直接给 $\|\mathbf1_{\Lambda_i\le b}\Pi_i v_i\|\to0$。由于 $\Pi_i$ 约化 $\Lambda_i$，剩余模长不超过 $\|\mathbf1_{\Lambda_i>b}v_i\|$，其上极限随 $b\to\infty$ 归零。去质量截断用投影收缩。单磁部分则按磁预解波的强收敛和稠密性。此证没有假定磁投影一般可跨切线传递。

[transfer]: ../../20261211-ising-c4-03-even-channel/layer/transfer.md#强副本的外变量
[pair]: ../../20261211-conformal-locality/horizon/pair.md#一个有界的原函数
