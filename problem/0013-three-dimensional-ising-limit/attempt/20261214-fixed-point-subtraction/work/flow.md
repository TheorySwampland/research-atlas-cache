# 截锥预解增量的正平方公式

采用 02 [截锥模群 (2)][cap]、[精确内部型 (3)、(6)][int]、[单磁质量 (1)–(3)][one]、[复热波][gauss]和[截锥位置及单位][off]的候选前提。用同一增广网。$X$ 是任一实际磁切线，$K_X(1)=1$，$\psi_X=\Psi_X(i e_0/2)$ 是范数一的磁波。取
$$
       C_R=V_+\cap\{u<R\},\qquad
       \mathsf P_{X,\nu}(R)=\langle\psi_X,
           (1+e^{2\pi\nu}\Delta_{C_R})^{-1}\psi_X\rangle .
$$
对每个实 $\nu$，$0\le\mathsf P_{X,\nu}\le1$，且随 $R$ 非降。$\nu=0$ 对应[整锥图上的单一投影][axis]，本篇只用有限 $R$。和[逐点导数](band.md)不同，本篇保留一枚有界的读数。它的导数要**先在光动量上相加，再作平方**。不能把已有的非相干能量下盖直接移来。

## 1　结论

相位 $au+bv-ky$，$u=t-x,\ v=t+x,\ 4ab=k^2+M^2$，$M$ 为真实内部质量。测度为 $db\,dk/b$，单磁质量测度取[单磁质量 (1)][one]规范。记
$$
 H=M^2,\ Q=\Lambda^2,\quad Y=i\partial_k,\quad
             A=(k^2+H)/4,\quad L=Y^2+Q .
$$
$J$ 为单磁嵌入，$w(z)=J e^{-z m^2/4}$。将 $X$ 换到 $W=\sigma_{\frac12\log\epsilon}X$，$n_X(\epsilon)=\sqrt\epsilon K_X(\sqrt\epsilon)$。对 $r>0$，定义
$$
 \begin{aligned}
    \mathcal F_{\epsilon,\nu}(r,z)
      =\int_0^\infty b^{-1/2-i\nu}
       \exp\left[-\frac b2-\frac{z^2}{2b}
                              +\frac{i\epsilon z^2}{4rb}\right]
       e^{-ibQ/r}w\big((\epsilon/2+ir)/b\big)\,\frac{db}{b}.
 \end{aligned}
$$
这里 $z$ 是**实**横向参数。积分在 $z\ne0$ 定义。对固定 $\epsilon,r$，$M\mathcal F$ 与 $z\mathcal F$ 在 $z$ 上二次可积。不必对 $\mathcal F$ 本身取无权二次范数。则
$$
 \boxed{\quad
      \mathsf P_{W,\nu}'(r/\epsilon)
       =\frac{\epsilon}{4\pi n_X(\epsilon)}
           \int_{\mathbb R}
              \left\|\left(H+\frac{\epsilon z^2}{r^2}\right)^{1/2}
                        \mathcal F_{\epsilon,\nu}(r,z)\right\|^2 dz .
           \quad}                                                    \tag{1}
$$
左边对 $W$ 中的截面参数求导，$W$ 保持不动。作为校验，对 $\nu$ 积分给
$$
            \int_{\mathbb R}\mathsf P_{X,\nu}'(R)\,d\nu
                               =(k_X^+)'(R).                         \tag{2}
$$
这里 $k_X^+$ 是[全锥稿 (1)][cone]用的截锥生成元期望，而非预解。即使未知大端 $(k_X^+)(\infty)$ 有限，对每个 $\nu$ 仍有
$$
         \int_0^\infty \mathsf P_{X,\nu}'(R)dR\le1,\qquad
         0\le R\,\mathsf P_{X,\nu}'(R)\le C,\qquad
                     R\,\mathsf P_{X,\nu}'(R)\longrightarrow0
                          \quad(R\to\infty,\ X,\nu\ \text{固定}).   \tag{3}
$$

## 2　只有一项留下来

设 $B$ 是楔的正向推进生成元，$e^{itB}$ 把变量 $b$ 换为 $e^t b$。由[截锥模群 (2)][cap]，
$$
 K(C_r)=V_r B V_r^*,\qquad
 V_r(b)=e^{ir A/b}e^{ib L/r},\qquad
                 K(C_r)=-(2\pi)^{-1}\log\Delta_{C_r}.
$$
$V_r$ 逐 $b$ 作用。在 $\operatorname{Dom}\sqrt A\cap\operatorname{Dom}\sqrt L$ 上，[精确内部型 (6)][int]换到本篇单位即
$$
          e^{-ilL} A e^{ilL}=A+lD+l^2 L
$$
的型等式，$D$ 表一次项。于是按型计算
$$
        \frac1i V_r(b)^*\partial_r V_r(b)
                    =\frac A b+\frac D r .
$$
第二项不含 $b$。取两份光动量 $b,c$，
$$
 \frac d{dr}\langle V_r(b)^*\xi(b),V_r(c)^*\xi(c)\rangle
       =i(1/b-1/c)\,
          \langle\sqrt A V_r(b)^*\xi(b),
                          \sqrt A V_r(c)^*\xi(c)\rangle .           \tag{4}
$$
这里取 $\xi(b,k)=e^{-b/2}e^{-d k^2/(4b)}w(d/b)$，$d>0$。这是虚点 $u=id,\ v=i/2,\ y=0$。在每个正紧 $b$ 带上，可先直接对 $V_r^*\xi$ 微分。因 $e^{-irA/b}\xi$ 在 $A,L$ 两个算子域上连续，后一域用[单磁支撑 (3)][one]的复高斯长度估计即可，亦可用余弦时间分片。乘第二份相位保持共同型域。把一阶导数同另一槽配对，再用型恒等式即得 (4)。未对 $D$ 作自伴性假定。

在 $\log b$ 表示，$(1+e^{2\pi\nu-2\pi B})^{-1}$ 的卷积核为
$$
         \tfrac12\delta_0(t)+\frac{i}{4\pi}e^{i\nu t}
                       \operatorname{pv}\frac1{\sinh(t/2)} .
$$
用[预解核 (5)][kernel]换元，或对标量乘子先求导再作 Fourier 变换。让 $t=\log(b/c)$。微分时 (4) 的 $1/b-1/c=-2\sinh(t/2)/\sqrt{bc}$ 正好消去主值。得
$$
 \boxed{\quad
  \frac d{dr}\langle \xi,(1+e^{2\pi\nu}\Delta_{C_r})^{-1}\xi\rangle
     =\frac1{2\pi}\left\|
          \int_0^\infty b^{-1/2-i\nu}
                            \sqrt A\, V_r(b)^*\xi(b)\frac{db}{b}
                       \right\|^2 .\quad}                           \tag{5}
$$
这是一份正平方，$b$ 上只剩单项核。在共同正紧光动量带先用平滑截断，去掉 $|t|<\eta$ 作普通积分。对 $r$ 在正紧段上积分后再送 $\eta\downarrow0$。主值截断在普通二次范数上一致有界且强收敛，可在 $|t|\le1$ 减掉 $2/t$ 的核后用正弦积分的有界性。导数项由 (4) 直接消掉奇点，支配收敛。两边都连续于 $r$，故恢复导数。

去光动量截断时，有共同可积上盖。具体地按单磁谱、对 $k$ 的高斯积分及上式的相位共轭，有
$$
       \|\sqrt A V_r(b)^*\xi(b)\|
       \le C_{d,r}\sqrt b\,e^{-b/2} b^{1/4}
                  \big(b^{\delta_-/2}+b^{\delta_+/2}\big).          \tag{6}
$$
确实在 $\sqrt A$ 项上，$|k|,M$ 各多付 $\sqrt b$。另一个费用为 $(b/r)\|\sqrt L e^{-ir A/b}\xi(b)\|$，$Y$ 的高斯导数和 $\Lambda$ 的复热波界各付 $O_{d,r}(b^{-1/2})$。$\Lambda$ 界也可以换单位将 $(d+ir)/b$ 变为 $d+ir$，再用同一份余弦分片的均匀上盖。各常数在 $d,r$ 的正紧段可统一。故 (5) 的向量积分绝对收敛，一致于 $\nu$，并连续于 $r$。这也足以用 $r$ 的积分形式撤截断。

## 3　焦点和单位

对 $V_r(b)^*\xi(b)$ 的外横动量直接作一次自由高斯演化，得到
$$
        \left(\frac r{id}\right)^{1/2} e^{-b/2}
               e^{-r^2 k^2/(4db)+irk^2/(4b)}
                         e^{-ibQ/r} w((d+ir)/b).
$$
因为 $e^{-ibY^2/r}$ 给原高斯的分母 $1+i(d+ir)/r=id/r$。平方根由时间零连续选支，只有共同相位。取 $d=\epsilon/2$，$k=\sqrt\epsilon z/r$，代入 (5)。换网的单位时，先把 $W$ 中的半单位虚时点换成 $X$ 中虚时 $\sqrt\epsilon/2$，再作 $u$ 乘 $\sqrt\epsilon$、$v$ 除以 $\sqrt\epsilon$ 的推进。该点变为 $\xi$ 所用的虚点，截面参数 $R$ 变为 $r=\epsilon R$。向量平方范数除以 $K_X(\sqrt\epsilon)$。故求关于 $R$ 的导数时还要乘 $\epsilon^{3/2}/n_X(\epsilon)$。结合 $dk=\sqrt\epsilon\, dz/r$、$r/d=2r/\epsilon$ 及 $A=(k^2+H)/4$，即得 (1)。

在 (1) 取 $\epsilon=1$，关于 $\nu$ 用 Plancherel，余下
$$
    \frac12\int_{\mathbb R}\int_0^\infty
        e^{-b-z^2/b}
        \left\|(H+z^2/R^2)^{1/2}
                  e^{-ibQ/R}w((1/2+iR)/b)\right\|^2
                                      \frac{db}{b^2}\,dz.
$$
按 $z$ 积分，第一项为 $\tfrac12\sqrt\pi\int e^{-b} b^{-3/2}\|M e^{-ibQ/R} w((1/2+iR)/b)\|^2 db$，第二项为 $1/(8R^2)$，用 $\|\psi_X\|=1$。在[逐点导数 (1)](band.md)取 $x=4b,s=2R$，再用实结构作共轭，正是 (2)。没有交换无限半径极限和模谱的一次矩。

最后，沿 $t=\log R$，$C_R$ 是一个固定截锥的推进像。$B^j\psi_X$ 在 $j=0,1,2$ 有共同范数上盖，因 $B=-i\partial_{\log b}$，作用在磁波上只多出能量多项式。故该有界预解的期望关于 $t$ 有共同的一、二阶导数上盖。非降和取值在 $[0,1]$ 即给 (3)，还给 $R\downarrow0$ 时相同的定性极限。

[cap]: ../../20261211-ising-c4-02-entropy/loss/limit.md
[int]: ../../20261211-ising-c4-02-entropy/review/internal.md
[one]: ../../20261211-conformal-locality/light/scalar.md
[gauss]: ../../20261213-bridge-entropy/work/anglegap.md
[off]: ../../20261211-ising-c4-02-entropy/isolate/cap.md
[axis]: ../../20261211-ising-c4-02-entropy/axis.md
[cone]: ../../20261213-bridge-entropy/work/boostcone.md
[kernel]: ../../20261211-ising-c4-07-radial-comparison/cone/modular.md
