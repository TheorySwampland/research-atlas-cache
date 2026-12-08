# 去掉两次单独换源后的并合剪切

取[原切面、原两磁窗和磁配对](cut-pairing-coefficient.md)。对一条面对角 $b,c$ 和一种远端分配 $z,y$，固定原磁权 $g=G(b,z)G(c,y)$。在两份独立原电流中，第一色的源可取 $bz$ 或空，第二色可取 $cy$ 或空。用 $P_{ij}$ 表示这四套律中 $b,c$ 在并图相连的概率，$i,j=1$ 表示对应色带源。所有比较均乘同一 $-2g$，远端的两种分配各取一半，然后对面对角作差并按原切面求和。把 $P_{11}-P_{10}-P_{01}+P_{00}$ 的这个读数记为 $I_R$。令 $D=G(e_q+e_n)$。在原格精确有
$$
                        I_R=N_1-(1+D^2)W_1.                            \tag{1}
$$
这里有磁源的两份电流均处于原耦合，三项参照使用同一临界格上的无源原电流，允许任意长的面外连接。$I_R$ 测量两个磁源分配对并合概率的混合有限差，是四种律的带符号比较。

沿正 Coulomb 留数、非零接触尺度，若原平移 Ward 匹配，则
$$
              r I_R\ge\mathcal C_R/50+o(1),\qquad
              r I_R\ge(\mathcal C_R-rW_1)/10+o(1).                    \tag{2}
$$
沿弱分支，$W_1=O(\delta_R)$，同一匹配要求 $rI_R=\mathcal C_R+o(1)$。即使只测量原四条面边全部空置的真实并合，也仍可把其逾七成接触的贡献定位到该条件下的两色混合差。

## 一份无源电流的开关

在任一图 $H$，$\partial n=A$ 并 $\partial m=\varnothing$ 时沿 $b,c$ 换色，得到
$$
   \langle\sigma_A\rangle_H\,\mathbb P^{A,\varnothing}_H(b\leftrightarrow c)
      =\langle\sigma_{A\triangle\{b,c\}}\rangle_H G_H(b,c).
$$
若 $A=\varnothing$，即给 $P_{00}=D^2$。若 $A=bz$，则 $gP_{10}=D G(c,z)G(c,y)$，同理 $gP_{01}=D G(b,z)G(b,y)$。其和只含两枚同角磁腿。在整个切面沿 $q$ 平移一格，于每条 $q$ 线上逐行配消，故 $P_{10}+P_{01}$ 的有向读数严格为零。每条固定线两端的乘积趋零，面上有向差按原窗可先截线再耗尽，亦可用[整行两字符的分部求和](face-merger-shear.md)。$P_{11}$ 给原 $N_1-W_1$，$P_{00}$ 给 $-D^2 W_1$，证 (1)。

## 用近邻与斜邻的差校准 (2)

记 $G_1=G(e_n)$，在过 $q$ 键镜的正半格取 $u,v=u+e_n$ 紧邻镜面，写 $J$ 为异号域。两枚奇自旋腿的折叠给
$$
 G_1-D=2\mathbb E[1_{u,v\in J}G_J(u,v)]
 \ge \tfrac12\tanh(2\beta_c)(1-G_1)^2 .
$$
当两站都在 $J$ 时，最近邻有效键为 $2\beta_c$，删去其它键给上式所用的下界。两个异号指示的联合概率为 $(1-2G_1+\langle\sigma_u\sigma_{\theta u}\sigma_v\sigma_{\theta v}\rangle)/4$，GKS 给至少 $(1-G_1)^2/4$。令 $t=\tanh\beta_c\in[1/5,253/1000]$，则 $\tfrac12\tanh(2\beta_c)\ge5/26$。写 $G_1=D+h$ 并展开平方，得
$$
                     G_1\ge D+\tfrac5{36}(1-D)^2.                     \tag{3}
$$

令 $p=2r\gamma L_c\le rr_1$。同一原格的一键翻号比为 $r_1=\cosh(2\beta_c)-\sinh(2\beta_c)G_1$。令 $x=t^2$，$k=8x/(1+6x+x^2)$，$q_0=(1-x^2)(1+4x+x^2)/(1+6x+x^2)$。由[六邻星腔的式 (3) 及其末段矩下界](star-crossing-bound.md)，实际有
$$
 r q_0\le 1-k(1+g_3)/4-c_\beta,\qquad
 c_\beta=\frac{(1-x)x^2(7-13x-45x^2-15x^3+9x^4+3x^5)}
 {(1+6x+x^2)(1+15x+15x^2+x^3)}>3/1000.
$$
末界可逐因子用 $1/25\le x\le 65/1000$。又 $g_3=G(2e_n)+2D\ge D^2+2D$，由经过横邻的 GKS 得到。[原红外证书](source-exterior-deficit.md)给 $2t(1+D)^2\le 2\beta_c(1+g_3)<852/1000$。对 $t$ 每千分之一小段使用[自由立方体一键、三键翻号比之积](verify_bernoulli_face.py)的共同上盖。以下有理数代码同时验证 $1-p(1+D^2)>1/50$ 和 $1-p(1+D^2)>(1-p)/10$。$k$ 在物理区间递增，$q_0=(1-x^2)(1-2x/(1+6x+x^2))$ 递减，(3) 右侧递增，其余端点均按显示的因子取值。

```python
from fractions import Fraction as F
from verify_bernoulli_face import cube_partition_ratio

for i in range(200, 253):
    lo, hi = F(i, 1000), F(i + 1, 1000)
    x, X = lo**2, hi**2
    cap = cube_partition_ratio(i)
    k = 8*x/(1 + 6*x + x*x)
    q = (1 - X*X)*(1 + 4*X + X*X)/(1 + 6*X + X*X)
    for j in range(1000):
        d, D = F(j, 1000), F(j + 1, 1000)
        if 2*lo*(1 + d)**2 > F(852, 1000):
            break
        r = min(1, (1 - k*(1 + d)**2/4 - F(3, 1000))/q)
        near = d + F(5, 36)*(1 - d)**2
        r1 = min(1, (1 + X)/(1 - X) - 2*lo*near/(1 - x))
        p = min(cap, r*r1)
        gap = 1 - p*(1 + D**2)
        assert gap > max(F(1, 50), (1 - p)/10)
```

原正磁窗中 $rW_1=p\mathcal C_R+o(1)$、$rN_1=\mathcal C_R+o(1)$，代入 (1) 得 (2)。

## 两色全空面的同一混合差

删去四条面边得 $H$，记 $\pi=Z_H/Z_G$，$D_H=G_H(b,c)$，$X_i(v)=\pi G_H(i,v)$。按[空面重数恒等式](plaquette-current-multiplicity.md)，原全图已并合、四条面边均空的有向份额严格为 $\pi N_1-W^X$，$W^X$ 是用 $X$ 代替普通单角腿的交叉项。这也等于对两份 $H$ 上的带源电流作 $P_{11}$ 的读数，磁权取 $X_b(z)X_c(y)$。用同一磁权在 $H$ 上更换一色及两色源为真空，按前述四项差定义 $I_R^{\rm empty}$。

在 $H$ 作一次开关，单源两项之和贡献 $-2D_H T^X$，其中 $T^X$ 是同角乘积在 $A,D$ 上相加再扣 $B,C$ 的切面和；真空项贡献 $-D_H^2 W^X$。这里每个面元周围都删除自己的四边，故不能再把 $T^X$ 逐行平移消掉。恰有
$$
 I_R^{\rm empty}=\pi N_1-(1+D_H^2)W^X+2D_H T^X.                     \tag{4}
$$
弱分支中，$T^X,W^X$ 各自为 $O(\delta_R)$：每个对角差由 $0,d$ 与 $q,n$ 两个互补字符对组成，总含两格差。[空面磁腿的切面绝对壳界](plaquette-current-multiplicity.md)可逐项应用。故若匹配成立，$r I_R^{\rm empty}=\pi\mathcal C_R+o(1)$，其中原格 $\pi>7/10$。这给出了真正空面带源并合超过七成份额中，单独更换任一磁源所能解释的有向量之和为 $o(1)$。

正 Coulomb 分支中，用同一空面公式里已标定的磁比 $x_0,x_d$。$W^X=4\langle[X_0,X_d]-[X_q,X_n]\rangle_{\rm cut}$，而 $T^X=4\langle[X_0,X_d]+[X_q,X_n]\rangle_{\rm cut}$。按整行字符等分，分别为 $(x_0x_d+1)W_1/2$ 和 $(x_0x_d-1)W_1/2$，各加 $o(1)$。因而
$$
 I_R^{\rm empty}=\pi N_1-
       \tfrac12\{(1-D_H)^2x_0x_d+(1+D_H)^2\}W_1+o(1).               \tag{5}
$$
(1)、(4) 已把双磁源在临界电流并合上的不可加响应从两个单源响应中分离出来。控制这个混合差的实际系数仍是所缺的估计。

## 保留真实面边，只把面外换成临界无源双流

还有一个只打乱面外连通的比较。取原带源双流在面内的真实支撑和原配对权，将其面对角并合检验的面外部分替换为 $H$ 上两份独立无源临界电流的并图，这两份流也独立于原流。记其切面读数为 $S_{\rm vac}$。 原已并合份额与该读数之差只测量面外分划的更换，其中也容许原面内任意重数。若正留数分支 Ward 匹配，则
$$
                r(N_1-W_1-S_{\rm vac})\ge\mathcal C_R/500+o(1).      \tag{6}
$$
此处使用临界无源电流完整连通分划，无须对其路径长度或所用格边作稀释。

设 $u=G_H(A,B)$ 为相邻角在删面图中的二点相关。换色给无源双流中这两角接通的概率严格为 $u^2$。由方格对称性，四对相邻角接通数期望为 $4u^2$。按[面外布线的六种分划](wired-plaquette-shear.md)作面对角差，在原面内已并合份额 $S_J$ 之上，只有恰有单个相邻对、恰有两对平行相邻对的分划型可能给正增量。两型增量各至多 $(21/100)W_1$、$(29/100)W_1$ 加 $o(1)$，仍用原脚本核验。其发生率 $a,b$ 只须满足 $a+b\le1$、$a+2b\le4u^2$。对角已接通的各类原上界为负。于是 $S_{\rm vac}\le S_J+E(u) W_1+o(1)$，其中
$$
       E(u)=\min\{(84/100)u^2,\ 13/100+(32/100)u^2,\ 29/100\}.
$$
第一上盖用 $0.29\le2(0.21)$，第二个将成本写成 $0.13(a+b)+0.08(a+2b)$。

只将边 $AB$ 添回 $H$，得 $G_1\ge(t+u)/(1+tu)$，故 $r_1\le(1-tu)/(1+tu)$。此外 GKS 给 $D\ge G_1^2$（对角的两步折路），从而上段星腔估计可用 $1+g_3\ge(1+G_1^2)^2$。联合 $S_J/W_1\le e/(1-e)+o(1)$，$e=t^2/(1-t^2)$，只须证 $1-p\{1/(1-e)+E(u)\}>1/500$。下列有理数核验沿用上段的 $lo,hi,x,X,cap,k,q$（在同一耦合循环内）。它对 $u\in[0,1]$ 作整段检验，不需估计无源双流的大尺度连通率。

```python
from fractions import Fraction as F
from verify_bernoulli_face import cube_partition_ratio, interval_matrix, verify_partition

matrix = interval_matrix()
verify_partition((0, 0, 1, 2), F(21, 100), matrix)
verify_partition((0, 0, 1, 1), F(29, 100), matrix)
for i in range(200, 253):
    lo, hi = F(i, 1000), F(i + 1, 1000)
    x, X = lo**2, hi**2
    cap = cube_partition_ratio(i)
    k = 8*x/(1 + 6*x + x*x)
    q = (1 - X*X)*(1 + 4*X + X*X)/(1 + 6*X + X*X)
    for j in range(1000):
        u, U = F(j, 1000), F(j + 1, 1000)
        near = (lo + u)/(1 + lo*u)
        r = min(1, (1 - k*(1 + near**2)**2/4 - F(3, 1000))/q)
        p = min(cap, r*(1 - lo*u)/(1 + lo*u))
        cost = min(84*U**2, 13 + 32*U**2, F(29))/100
        assert 1 - p*(1/(1 - X/(1 - X)) + cost) > F(1, 500)
```
