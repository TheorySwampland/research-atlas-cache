# 双镜铁磁管上的换色比可以持续损失

Lacia，`ising-trace`。这是对[独立样本定标](cost.md)的一项反测。两张站镜、竖直平移与正层转移、铁磁及最近邻仍在，**没有三维临界幂和全空间三轴置换**。因此它排除仅凭前几条性质给乘积正下界的办法，不是题定 Ising 的反例。全篇是有限矩阵手算。

## 结论

取截面 $\{-1,0,1\}^2$ 的双向无限管，横向自由，截面内所有最近邻边强度 $K>0$，四角竖边强度 $J>0$，其余五条竖边强度先取零。强度已含逆温。记[两层换色 (1)](exchange.md)与[独立定标](cost.md)的
$$
             R_n=\frac{A_n X_{n+1}Y_n}{B_n X_nY_{n+1}} .
$$
对任意 $K>0$，有
$$
 \boxed{\qquad
    \lim_{J\to\infty}\lim_{n\to\infty} R_n
        =\frac1{\rho+(1-\rho) f_p/f_m}<1 ,
      \qquad}                                                        \tag{1}
$$
其中 $\rho,f_p,f_m$ 在下节给出。对固定充分大的 $J$，把五条竖边都改为充分小的相同正强度，仍有 $\lim_{n\to\infty} R_n<1$。因此全部边都严格铁磁时，给定充分大的 $M$，$\prod_{n=M}^{N-1} R_n$ 也可随 $N$ 指数趋零。

## 去掉中心和四个边中点

用 $s$ 表一层四角自旋，$S=Z_{00}, D=Z_{11}, H=S D$，中心自旋写 $x$。取 $q=\cosh(3K)/\cosh K>1$。给定四角与中心，对每一枚边中点求和，若相应的两角都与中心同号则得 $2\cosh(3K)$，否则 $2\cosh K$。略去公共正因子，再对中心求和得一层权 $W$ 及 $f(s)=E[x\mid s]$。
$$
\begin{array}{c|c|c}
  \text{四角图样}&W&f\\ \hline
  \text{全同号}&W_p=q^4+1&\operatorname{sgn}(S) f_p\\
  \text{三比一}&W_m=q^2+1&\operatorname{sgn}(S) f_m\\
  \text{对角同号的二比二}&W_d=2&0\\
  \text{邻边同号的二比二}&2q&0
\end{array}
\qquad
  f_p=\frac{q^4-1}{q^4+1},\quad
  f_m=\frac{q^2-1}{q^2+1},\quad
  \rho=\frac{W_m}{W_p}.
$$
故 $0<\rho<1$ 且 $0<f_m<f_p$。在三比一的八个图样上，$|S|=|D|=1/2$，在其余图样上 $H=0$。各层边中点和中心在给定各层四角后彼此按层独立。

## 三种字符

取 $\varepsilon=e^{-2J}$，$d(s,t)$ 为两份角图样的 Hamming 距离。对称转移矩阵为
$$
         T_{st}=\sqrt{W(s)W(t)}\,\varepsilon^{d(s,t)} .
$$
它正定，因中间矩阵为四份 $\left(\begin{smallmatrix}1&\varepsilon\\\varepsilon&1\end{smallmatrix}\right)$ 的张量积。最大特征值为 $\lambda$，正单位向量为 $v$。令 $\pi(s)=v_s^2$，$P(s,t)=T_{st}v_t/(\lambda v_s)$。即得无限管自由态在四角上的平稳转移。

按整体翻号和两张站镜分字符。翻号偶且两镜各奇的槽只有 $H$ 一维。确实对四角的 Walsh 单项式，零次与四次是平凡字符，二次的两个对角积之差张成唯一的这枚字符，其余两对平行边的轨道各有一张固定镜。于是 $PH=\theta H$，$\theta>0$。由可逆性
$$
 \begin{aligned}
      A_n&=\theta^n E_\pi[H f\,P D],&
      B_n&=\theta^n E_\pi[H D\,P f],\\
      X_n&=\langle S,P^n f\rangle_\pi,&
      Y_n&=\langle D,P^n D\rangle_\pi .
 \end{aligned}                                                       \tag{2}
$$
特别第一行的高度因子相同。

翻号奇、两镜各偶的槽和翻号奇、两镜各奇的槽都为二维。分别是一次字符和乘上四角积的三次字符。前者可取基为 $S$ 限于三比一与全同号图样，后者可取 $D$ 限于三比一与对角同号图样。这两组基下 $T$ 的非对角元严格正。每份三比一图样到两枚对应纯色图样的距离为一和三，其中距离一的图样其 $S$ 或 $D$ 与原值同号，于是相减只留下正的 $\varepsilon-\varepsilon^3$ 倍。故两槽的最大特征值 $\lambda_S,\lambda_D$ 都单纯，在相应两份基上的系数同为正。各自与 $v S,v f$ 或 $v D$ 的重叠严格正。由 (2)
$$
       \lim_n X_{n+1}/X_n=\lambda_S/\lambda,\qquad
       \lim_n Y_{n+1}/Y_n=\lambda_D/\lambda .
$$

## 先长管，后强竖键

$\varepsilon\downarrow0$ 时 $T$ 趋于对角权。故 $\lambda,\lambda_S\to W_p$，$\lambda_D\to W_m$。$v$ 集中到两枚全同号图样，分量相同记为 $v_p$。由对称性，全部三比一图样有共同分量 $v_m$。其特征方程给
$$
          v_m/\varepsilon\longrightarrow
                      \frac{\sqrt{W_m W_p}}{W_p-W_m}\cdot\frac1{\sqrt2}.
$$
确实每一份只有一枚全同号图样距一，另一枚距三，余下非自身的图样分量趋零。$W_p-W_m>0$。因此从任一三比一图样出发，$P$ 在极限中以概率 $\rho$ 留在原处，以概率 $1-\rho$ 去唯一距一的全同号图样。这给出
$$
       (P D)(s)=\rho D(s)+o(1),\qquad
       (P f)(s)=\big[\rho+(1-\rho) f_p/f_m\big]f(s)+o(1)
$$
在三比一图样上一致。代进 (2) 第一行，只有这八项有贡献，公共的 $v_m^2$ 可先消去，$H f D$ 各项均严格正。于是
$$
        A_n/B_n\longrightarrow
                  \rho/[\rho+(1-\rho)f_p/f_m]\quad(J\to\infty)
$$
与 $n$ 无关。乘上独立比的极限 $1/\rho$ 即得 (1)。

最后恢复五条正竖键。固定已使 (1) 内极限严格小于一的有限 $J$，取全层九站的有限对称转移矩阵。零附加强度时，非零谱及字符限制与四角矩阵相同。具体写从四角向全层的等距为乘以给定四角的条件概率平方根，其余自由度即核。上述三枚非真空槽各自的最大特征值在本槽内严格正且单纯，所需的重叠及 (2) 第一行的主系数都非零。连续微扰保留这些性质，因而 $n\to\infty$ 的比值连续。没有用 $n$ 有界时的连续性代替这里的长管极限。

反测的机制在于中心对全同号和三比一图样的条件磁化不同。只在一条联合传递中，换色终端的 $H$ 会删去全部纯色图样，独立传递并不作这项删除。若要从原格取得[累计损失 (1)](cost.md)的反向界，还需要能区别这种局域差在三维临界时是否可累积的输入。
