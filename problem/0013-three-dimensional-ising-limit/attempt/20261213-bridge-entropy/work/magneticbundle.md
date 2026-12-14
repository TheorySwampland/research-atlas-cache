# 单张规格的磁荷，以及不需可和跟踪的留管判据

## 1　新结果

用[奇磁传递第 1–4 节](periodfield.md)和[裸点传递 (2)](periodpoint.md)相同的候选原格输入。这里不假设有周期、固定端或任何低谱限制。记 $\mathcal K=q(K)$，不假设 $q$ 单射。$H$ 是自治规则保留的翻号奇位。$\mathcal V$ 为指数局域、带根、翻号奇的标量读数空间，$B_z$ 是规格 $z$ 的单层求和后验算子，$B_z^{(n)}$ 为从 $z$ 沿自治规则 $\mathcal R$ 的连续 $n$ 步乘积。

* 在 $\mathcal K$ 以及原格全部合格真实有限层规格的闭包上，同一枚磁荷泛函 $a_z$ 可由**单张规格**读出，$a_z H=1$。$a_z$ 在对偶范数中为 Hölder。磁单位每步有精确的正乘数 $d_z$，同样只读 $z$。由规格确定的有限长乘积可按指数精度求这两项。特别对原格有限层不需先取切线。
* 对固定有限程、平移及立方不变的充分小铁磁加键和逆温变化，取固定的合规大入口宽 $s$，$R_j=sb^j$，用本模型自己的条件比实施同一规则，得 $z_j$。存在固定 $\rho_*>0$，若从入口到第 $j$ 层都在 $\mathcal K$ 的 $\rho_*$ 管内，则以本模型自身的 $p$ 窗标准差 $\widetilde Z$ 定标时有
$$
 c b^{-\beta'(h-i)}\le \widetilde Z_{R_h}/\widetilde Z_{R_i}
                \le C b^{-a'(h-i)}\qquad(0\le i\le h\le j),         \tag{1}
$$
其中 $1/2<a'<a\le\beta_0<\beta'<3/4$ 可预置。若无限留管，真实逆温必为临界，自发磁化为零。
* 为读回归一场 $\widetilde Y$，甚至无须整个末段同时选择最近点。若 $0\le i\le j$，$X\in K$，$\epsilon=\|z_i-q(X)\|$，只需在 $i$ 后取 $n$ 步，$1\le n\le j-i$，有
$$
 d_{\rm mag}(\widetilde Y_{R_{i+n}},S^nX)
                \le C\big(e^{-\omega n}+e^{C n}\epsilon^\omega\big) \tag{2}
$$
其中 $\omega>0$。特别记
$\delta_j=\sup_{\lfloor j/2\rfloor\le h\le j}\operatorname{dist}(z_h,\mathcal K)$，则
$$
 \boxed{\qquad
 \operatorname{dist}_{d_{\rm mag}}(\widetilde Y_{R_j},K)
                      \le C(e^{-\omega' j}+\delta_j^{\omega'}).
 \qquad}                                                           \tag{3}
$$
实际扰动可以固定。即使 $\operatorname{dist}(z_j,\mathcal K)$ 衰减任意慢、有无穷总和、沿途不跟踪任何指定单轨，只要它趋零，所有归一自旋场切线仍属于 $K$。结论包括全部实格距及沿同列的固定阶混合矩。这在一般 $K$ 上只给包含，未证明包含必为相等。

## 2　单张表上的磁荷

对原格真实有限层 $z$，胞宽 $r$，用[奇磁传递 (2)](periodfield.md)的 $\alpha_r$，先形式定义 $a_z=\alpha_r/\alpha_r(H)$。对 $z=q(X)$ 同样取 $\alpha_X/\alpha_X(H)$。分母共同有正上下界，由[自治稿 (3)][flow]的正磁荷及真实列传入。定义暂可依赖实现。固定同一实现，未来走 $n$ 步，有
$$
 B_z^{(n)}V=u_n\big(W_n\alpha(V)+O(e^{-\gamma n})\|V\|\big).
$$
其中 $u_n$ 为 $m_{rb^n}/m_r$ 或 $r_X(n)$，$\alpha$ 为起点对应的未定标磁荷，$W_n$ 为对应末点预测，两者范数有共同上界，$\|W_n\|$ 有正下界。有限层下界只需末层充分晚，按奇磁传递第 3 节的紧性证明即可。所有有限层的余项一致。记 $P=B_z^{(n)}$，有
$$
   \|P\|\le C\|PH\|,\qquad
   \frac{\|PV-a_z(V)PH\|}{\|PH\|}\le C e^{-\gamma n}\|V\| .         \tag{4}
$$
故任取 $\lambda\in\mathcal V^*$，$\|\lambda\|=1$，$\lambda(PH)=\|PH\|$，则 $\lambda P/\lambda(PH)$ 逼近 $a_z$ 的对偶范数误差至多 $C e^{-\gamma n}$。这证明实现无关性。另有
$$
             d_z=a_{\mathcal R z}(B_z H),\qquad
        a_{\mathcal R z} B_z=d_z a_z .                              \tag{5}
$$
在切线这是奇磁传递 (1)，在有限层是[裸点稿第 2 节](periodpoint.md)磁荷保持对 $b^3$ 个位置求和。特别
$$
 \prod_{i=0}^{n-1}d_{\mathcal R^i z}
     = b^{3n}\frac{\ell(H_r)}{\ell(H_{rb^n})}
     \quad\text{或}\quad r_X(n)\frac{\alpha_X(H)}{\alpha_{S^nX}(H)}.
                                                                    \tag{6}
$$
乘积上下界为 $[c b^{(3-\beta_0)n},C b^{(3-a)n}]$。因而已把磁单位的变化分成一个在单张表上求积的量和有界的端点比。

说明 Hölder 性。两张规格相距 $\delta$，前 $n$ 步算子乘积之差至多 $L^n\delta$，$L$ 固定。用局部解析上界，逐步的 Lipschitz 差乘粗乘积上盖求和即可，起点取近且 $L^n\delta$ 充分小。将 (4) 分别用于两张表，按 $\|PH\|\ge c b^{(3-\beta_0)n}$ 得
$\|a_z-a_{z'}\|\le C(e^{-\gamma n}+L^n\delta)$。取 $n$ 为 $\log(1/\delta)$ 的充分小倍数，同得 $d$ 的模，连续延至闭包。特别 (4) 读回磁荷不要求在两个乘积间连续选择取范泛函。

## 3　固定半径管内的正磁方向

取 $s$ 足够大，从合格的原格入口启动或先作固定段预处理。原格实际规格已充分靠近 $\mathcal K$，归一奇预测及磁荷一致受控。微扰首层核冻结，以后按自身规格计算。令
$$
 V_i=\widetilde E\left[\sum_{x\in[0,R_i)^3\cap\mathbb Z^3}\sigma_x
                                      \,\middle|\,D'_i\right],
                 \qquad V_{i+1}=B_{z_i}V_i .
$$
每一步选最近点 $Q_i\in\mathcal K$，置 $m_i'=a_{Q_i} V_i$。这只是辅助单位，无需最近点选择连续。证明
$$
  m_i'>0,\qquad \|V_i\|\le C m_i',\qquad
 c b^{(3-\beta')(h-i)}\le m_h'/m_i'\le C b^{(3-a')(h-i)} .           \tag{7}
$$

固定大常数 $M$，在每隔 $k$ 步时要求 $\|V_i\|\le M a_{Q_i}V_i$。入口可做到，因 $\alpha_s(W_s)$ 趋于一，按奇磁传递第 3 节对任意晚期聚点均为一。若从新起宽开始，先作足够多固定预处理保证此条件。$a_{Q_0}$ 可按第 2 节换为邻近原格实际磁荷，有限段真实解析性允许再微扰。入口有固定正下界。各常数的选择顺序为先定 $M,k,\rho_*$，再取原格预处理足够晚，最后缩微扰球。

对基点 $Q_i$ 的真实圈外或圈内切线轨道，按 (4)–(6) 有
$$
       \|B_{Q_i}^{(k)}V_i\|\le
            C(1+Me^{-\gamma k})\, d_{Q_i}^{(k)} m_i',
 \qquad a_{\mathcal R^kQ_i} B_{Q_i}^{(k)}V_i=d_{Q_i}^{(k)}m_i' ,
$$
其中 $d^{(k)}$ 记乘积。先取 $M$ 大于常数的八倍且盖住入口，再定 $k$ 使 $Me^{-\gamma k}<1$，并使 (6) 的两端常数和各再付的因子二可吸收进预置指数。对固定 $k$，实际 $k$ 步乘积与该乘积之差为 $O_k(\rho_*)$，实际 $Q_{i+k}$ 距 $\mathcal R^k Q_i$ 为 $O_k(\rho_*)$。由第 2 节 Hölder 性，缩管后上述磁荷等式误差至多右端的一半，范数界可再付固定小余量。因此每个完整段保持该锥，磁荷按预置幂比较。段内 $0\le t<k$ 的每个前缀同样保持正磁荷，按固定步数付共同常数，不需段内仍是同一个锥。拼合即得 (7)。$s$ 及预处理固定后允许常数依赖入口。

## 4　读回，先不使用实际磁范数的下界

令 $F_i=(m_i')^{-1}\sum_x\delta_{x/R_i}\sigma_x$。由[磁源稿 (6)、(8)][probe]的条件方差及逐层压力估计，(7) 给单位宏观盒磁和在此单位的二次范数一致有界。具体在终层 $h$ 付
$$
 C\sum_{i\le h}b^{3(h-i)}(m_i'/m_h')^2
             \le C\sum_{l\ge0} b^{-(3-2\beta')l}<\infty .
$$
剩余终层条件预测的范数由 (7) 控制。以终窗为有限维稿 (2) 的单位窗，提前 $l$ 层停下，$N=b^l$，用阶梯和并将每个胞的磁和替为 $V_{h-l}$。均方根误差至多 $C(N^{-1}+N^{-3/2+\beta'})$，同[奇磁传递第 4 节](periodfield.md)。若改用相距不超过 $n$ 步的一套**参考单位**，只要它和实际单位在这段上有共同上下比，仍是同一界。

现在从 $i$ 起取 $n$ 步，$\|z_i-q(X)\|=\epsilon$。先限 $e^{C_0 n}\epsilon$ 充分小，$C_0$ 可任意预置大。令 $U=V_i/m_i'$，则
$$
            \|U\|\le C,\qquad
            A=\alpha_X U\asymp1
$$
后式由 $a_{Q_i}U=1$、$\|Q_i-q(X)\|\le2\epsilon$ 及第 2 节。对任意 $0\le t\le n$，算子乘积比较与秩一式给
$$
 \left\|\frac{V_{i+t}}{m_i' r_X(t)}-A W_{S^t X}\right\|
            \le C\big(e^{-\gamma t}+e^{C t}\epsilon\big).           \tag{8}
$$
而 $m_{i+t}'/(m_i'r_X(t))$ 有共同正上下界。直接将乘积比较投到 $a_{Q_{i+t}}$，用 (5)–(6) 的精确等式以及 $Q_{i+t}$ 距 $q(S^t X)$ 至多 $C e^{Ct}\epsilon$ 即得，短步也成立。

用 $m_i'r_X(n)$ 归一终窗，提前 $l=\lfloor\kappa n\rfloor$ 层停下。取 $\kappa$ 充分小，第 $i+n-l$ 层的读数按 (8) 换为 $A W_{S^{n-l}X}$。付 $C N^{\beta_0}$ 乘 (8) 的右端。字母边际按[奇磁传递第 4 节末](periodfield.md)同外表比较，参考律是任意切线的临界字母律。窗截半宽 $N^u$，带根读数截同半宽，外盒半宽 $N^v$，费用至多
$$
 C N^{\beta_0}
 \left( N^{-7(u-1)}+e^{-cN^u}+N^{a(u-v)/2}
                        +N^{3v/2}(e^{C n}\epsilon)^{1/2}\right).
$$
参考磁阶梯和与 $A S^n X$ 的误差按同一条件方差估计。先取 $u,v$ 足够大，再取 $\kappa$ 足够小，最后取 $C_0$ 充分大。于是参考单位下的终场在 $d_{\rm mag}$ 中距 $A S^n X$ 至多
$$
                       C(e^{-\omega n}+e^{C n}\epsilon^{1/2}).      \tag{9}
$$
在 $p$ 上读二次范数，因此大 $n$、上述小误差条件下，实际终窗的标准差在参考单位下有共同正下界。

固定一个足够大的 $n$，将 $\rho_*$ 再缩小到可用 (9)，对每一晚期终点从 $n$ 步前的最近点应用。即得 $R_h^3\widetilde Z_{R_h}\asymp m_h'$。入口后不足 $n$ 步的情形由有限能量、GKS 及固定窗非零给下盖。证 (1)。现在所有自身归一场均有 $d_{\rm mag}$ 一致直径界，所以去除小误差限制时，只须放大右端指数常数覆盖平凡界。按 $p$ 重归一 (9) 即证 (2)。取 $n$ 为 $\lfloor j/2\rfloor$ 与 $\lfloor c\log(1/\delta_j)\rfloor$ 中较小者，$c$ 足够小，得 (3)。有界倍率传递时 $K$ 上窗的统一下界保持，Wick 上盖给混合矩。

## 5　无限留管的物理含义

反设严格在有序侧。对原模型每条切线的单路奇传递，按[裸点稿 (2)](periodpoint.md)及 $r_X(n)/b^{3n}\le C b^{-an}$，取固定长段得到全 $\mathcal K$ 上严格收缩。任一位置串均成立。缩管继承收缩，故微扰正相中每站磁化为零，如[相界稿第 3 节](phasecoupling.md)。反设严格在无序侧，射线尖锐性给二点指数衰减，则 $\widetilde Z_R=O(R^{-3/2})$，与 (1) 矛盾。这里射线指对指定微扰后真实作用整体乘正数，有限程且最近邻有正下界，沿用相界稿第 4 节的条件。故无限留管已足以识别真实相界。

尤其若一个固定微扰的实际规格与原格同一时刻的实际规格之差趋零，则两份**自身归一**磁律也逐尺度趋同。取过去固定 $n$ 步的共同切线聚点，应用 (2)，再送 $n\to\infty$。这个结论容许磁单位之比缓慢漂移。尚未证明任一给定临界微扰都必留管，更没有由奇磁传递单独得到临界偶方向的收缩。

[flow]: ../../20261213-single-source-dynamics/work/flow.md
[probe]: ../../20261213-single-source-dynamics/work/probe.md
